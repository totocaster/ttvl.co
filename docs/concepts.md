# Concepts

A concept is an idea that is not built yet. It lives in `content/concepts/<slug>.md` with a `concept` block in its front matter, and its card appears on `/concepts/` and among the projects on `/projects/`, where the Show facet can pick concepts out.

## Draw a Blueprint

A concept's card shows a line drawing of its model on blueprint paper instead of a poster: blue lines and a pale blue grid on white, and light gray lines on dark gray paper in dark mode. `tools/blueprint.py` draws both from the model's meshes with Blender's Freestyle lines, then lays them on the paper at the card's 16:9.

```sh
uv run tools/blueprint.py spec.toml static/visuals/concepts/2026-12-07-desk-camera-blueprint.png
```

It writes the file you name and a `-dark` sibling beside it. Name the file with the concept's date and slug, and add it to the concept's front matter:

```yaml
concept:
  image: /visuals/concepts/2026-12-07-desk-camera.png
  blueprint: /visuals/concepts/2026-12-07-desk-camera-blueprint.png
```

The card picks the `-dark` file in dark mode when it exists. Without `blueprint`, the card shows `image`.

The spec is a TOML file that names the meshes (STL, OBJ, or glTF) and the camera. The docstring at the top of `tools/blueprint.py` lists every key. Keep specs outside the repository when their mesh paths name private folders. Blender must be installed: the tool looks for `$BLENDER`, then `/Applications/Blender.app`, then `blender` on the path. To start from a STEP assembly, export its parts as STL first; the docstring shows how with cadquery.

## Move a Concept to Projects

After building an idea, move its article into the Projects archive. This example uses the desk camera.

```sh
make graduate SLUG=desk-camera
```

The command moves `content/concepts/desk-camera.md` to `content/projects/desk-camera.md`. It renames the `concept` block to `project` and sets the build year to the current year. Pass `YEAR=2026` to set it explicitly. The original date, draft status, and image paths stay intact. It drops `blueprint`, so the card shows the project's `image` from then on; the blueprint files stay in `static/visuals/concepts/`.

1. Update the article and its description to say what you built. Check the category and add the new page to the appropriate hub’s curated list.
2. Update internal links to `/projects/desk-camera/`. Run `make serve-drafts` and check both archives. The old URL should open the new article through its [Hugo alias](https://gohugo.io/content-management/urls/#aliases).
3. When the article is ready, remove `draft: true` if present. Run `make cards` and `make cards-check`. Check the old social card listed as an orphan.
4. Review the two exact redirects in `.do/app.yaml`. Once the new article is live, merge those rules into the current DigitalOcean app spec before the catch-all rule. [Apply the updated spec](https://docs.digitalocean.com/products/app-platform/how-to/update-app-spec/). A Git push alone does not apply the rules. Hugo’s alias provides a browser redirect until the HTTP rules take effect.

Check both spellings of the old URL and the new page after deployment.

```sh
curl -sSI https://ttvl.co/concepts/desk-camera
curl -sSI https://ttvl.co/concepts/desk-camera/
curl -sSI https://ttvl.co/projects/desk-camera/
```

Both old URLs must return HTTP 301 with a `Location` pointing directly to `/projects/desk-camera/`. The new URL must return HTTP 200.
