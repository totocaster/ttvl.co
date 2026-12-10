# /// script
# requires-python = ">=3.11"
# dependencies = ["boto3"]
# ///
"""Move large files out of static/ onto the Space, and keep track of them.

    uv run tools/spaces.py static/downloads/guide.pdf [more files]
    uv run tools/spaces.py --check

A file over 1 MB that a page links to (a download, a clip) does not belong in
the repository: once pushed, it stays in its history for good. It goes to the
shared Space ttvl-websites (fra1), beside the walks and the stories, under
ttvl.co/ and its path in static/, named with a hash of its contents
(downloads/guide.4f1c2a9b0e.pdf), public, and cached for a year as immutable.
A PDF opens in the browser; any other download saves under its plain name.

For each file the tool
  1. uploads it, unless the Space already has it;
  2. records it in data/spaces.json: its old path, its address, size,
     SHA-256, type, and the date, which is how the site keeps track;
  3. puts the address in place of the old path (or of the file's previous
     address) everywhere in content/;
  4. moves the file out of static/ into the ignored .local/spaces/, at the
     same path, so the repository no longer carries it.

To replace a file, put the new version at its old path in static/ and run the
tool on it again: the record and the pages move to the new address. Nothing
is ever deleted from the Space.

--check lists the files in static/ over 1 MB that the pushed branch does not
have yet (move them before pushing), and any recorded file the Space does not
hold at its recorded size.

The key is the Spaces key scoped to ttvl-websites, read from the macOS
Keychain (service ttvl-websites-spaces) or from SPACES_KEY and SPACES_SECRET,
as tools/walks-media.py reads it.
"""
import argparse
from datetime import date
import hashlib
import json
import mimetypes
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys

import boto3
from botocore.config import Config
from botocore.exceptions import BotoCoreError, ClientError

ROOT = Path(__file__).resolve().parents[1]
STATIC = ROOT / "static"
LOCAL = ROOT / ".local/spaces"
RECORD = ROOT / "data/spaces.json"
BUCKET, REGION = "ttvl-websites", "fra1"
PREFIX = "ttvl.co/"
CDN = f"https://{BUCKET}.{REGION}.cdn.digitaloceanspaces.com/"
LIMIT = 1024 * 1024
TYPES = {".blend": "application/octet-stream", ".glb": "model/gltf-binary", ".spz": "application/octet-stream",
         ".step": "application/octet-stream", ".stl": "model/stl", ".3mf": "model/3mf"}
INLINE = ("application/pdf", "image/", "video/", "audio/")


def credentials():
    if os.environ.get("SPACES_KEY") and os.environ.get("SPACES_SECRET"):
        return os.environ["SPACES_KEY"], os.environ["SPACES_SECRET"]
    found = subprocess.run(["security", "find-generic-password", "-s", "ttvl-websites-spaces"], capture_output=True, text=True)
    account = next((line.split('"')[3] for line in found.stdout.splitlines() if '"acct"' in line), None)
    secret = subprocess.run(["security", "find-generic-password", "-s", "ttvl-websites-spaces", "-w"], capture_output=True, text=True).stdout.strip()
    if not account or not secret:
        sys.exit("No Spaces key: add one to the Keychain as ttvl-websites-spaces, or set SPACES_KEY and SPACES_SECRET.")
    return account, secret


def client():
    key, secret = credentials()
    # The Space sometimes takes a while to answer a large upload: wait longer, and retry.
    config = Config(retries={"max_attempts": 6, "mode": "standard"}, read_timeout=180, connect_timeout=20)
    return boto3.client("s3", region_name=REGION, endpoint_url=f"https://{REGION}.digitaloceanspaces.com",
                        aws_access_key_id=key, aws_secret_access_key=secret, config=config)


def load():
    return json.loads(RECORD.read_text())["files"] if RECORD.is_file() else []


def save(files):
    files = sorted(files, key=lambda f: f["path"])
    RECORD.write_text(json.dumps({"files": files}, indent=2, ensure_ascii=False) + "\n")


def content_type(path):
    return TYPES.get(path.suffix.lower()) or mimetypes.guess_type(path.name)[0] or "application/octet-stream"


def rewrite(old, new):
    """Replace a site path or an old address with the new one in content/; return how many."""
    # Not inside a longer path or address: nothing word-like or a slash on either side.
    pattern = re.compile(rf"(?<![\w/.-]){re.escape(old)}(?![\w.-])")
    count = 0
    for page in sorted((ROOT / "content").rglob("*")):
        if page.suffix not in (".md", ".html") or not page.is_file():
            continue
        text = page.read_text()
        changed, n = pattern.subn(new, text)
        if n:
            page.write_text(changed)
            print(f"  {page.relative_to(ROOT)}: {n} link{'s' if n > 1 else ''}")
            count += n
    return count


def move(paths):
    files = load()
    space = client()
    for given in paths:
        path = Path(given).resolve()
        if not path.is_file() or STATIC not in path.parents:
            sys.exit(f"Not a file in static/: {given}")
        site = "/" + path.relative_to(STATIC).as_posix()
        body = path.read_bytes()
        digest = hashlib.sha256(body).hexdigest()
        key = f"{PREFIX}{site[1:-len(path.suffix)]}.{digest[:10]}{path.suffix}" if path.suffix else f"{PREFIX}{site[1:]}.{digest[:10]}"
        kind = content_type(path)
        try:
            space.head_object(Bucket=BUCKET, Key=key)
            print(f"{site}: already in the Space")
        except ClientError as error:
            if error.response["Error"]["Code"] not in ("404", "NoSuchKey"):
                raise
            disposition = "inline" if kind.startswith(INLINE) else "attachment"
            print(f"{site}: uploading {len(body) / LIMIT:.1f} MB")
            space.put_object(Bucket=BUCKET, Key=key, Body=body, ACL="public-read", ContentType=kind,
                             ContentDisposition=f'{disposition}; filename="{path.name}"',
                             CacheControl="public, max-age=31536000, immutable", Metadata={"sha256": digest})
        url = CDN + key
        before = next((f for f in files if f["path"] == site), None)
        files = [f for f in files if f["path"] != site]
        files.append({"path": site, "url": url, "bytes": len(body), "sha256": digest, "type": kind,
                      "uploaded": date.today().isoformat()})
        save(files)
        links = rewrite(site, url)
        if before and before["url"] != url:
            links += rewrite(before["url"], url)
        if not links:
            print("  no page links to it yet: link to the address in data/spaces.json")
        target = LOCAL / site[1:]
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(path, target)
        print(f"  {url}\n  kept at {target.relative_to(ROOT)}")


def check():
    files = load()
    upstream = subprocess.run(["git", "ls-tree", "-r", "--name-only", "@{upstream}", "static"], cwd=ROOT, capture_output=True, text=True)
    pushed = set(upstream.stdout.split()) if upstream.returncode == 0 else set()
    problems = 0
    for path in sorted(STATIC.rglob("*")):
        rel = path.relative_to(ROOT).as_posix()
        if path.is_file() and path.stat().st_size > LIMIT and rel not in pushed:
            print(f"move   {rel} ({path.stat().st_size / LIMIT:.1f} MB)")
            problems += 1
    if files:
        space = client()
        for f in files:
            try:
                size = space.head_object(Bucket=BUCKET, Key=f["url"][len(CDN):])["ContentLength"]
            except ClientError:
                size = None
            if size != f["bytes"]:
                print(f"absent {f['path']} ({f['url']})")
                problems += 1
    print(f"{len(files)} recorded on the Space, {problems} to fix")
    return problems


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("files", nargs="*", help="files in static/ to move")
    parser.add_argument("--check", action="store_true", help="list large files to move and recorded files missing from the Space")
    args = parser.parse_args()
    try:
        if args.check:
            sys.exit(1 if check() else 0)
        if not args.files:
            parser.error("name the files to move, or pass --check")
        move(args.files)
    except (ClientError, BotoCoreError) as error:
        sys.exit(f"Spaces said: {error}")


if __name__ == "__main__":
    main()
