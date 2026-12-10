---
title: Off The Desk
date: 2026-12-10
description: "A Mac menu bar app that copies a sketch from my desk to the clipboard."
draft: true
project:
  year: 2026
  category: /project-humane
  description: "Press a key to photograph a sheet of paper, straighten it, and copy it to the clipboard."
  image: /visuals/off-the-desk/project-card.webp
  image_dark: /visuals/off-the-desk/project-card-dark.webp
---

<picture>
  <source media="(prefers-color-scheme: dark)" sizes="112px" srcset="/visuals/off-the-desk/app-icon-dark.webp 336w, /visuals/off-the-desk/app-icon-dark.png 1024w">
  <img src="/visuals/off-the-desk/app-icon.webp" sizes="112px" srcset="/visuals/off-the-desk/app-icon.webp 336w, /visuals/off-the-desk/app-icon.png 1024w" width="112" height="112" alt="Off The Desk app icon">
</picture>

Say I’m halfway through writing you an email and it would be easier to draw what I mean. I can leave the paper where it is, press Option-Command-K, then paste the drawing into the email. Off The Desk is the Mac app I wrote for that.

It lives in the menu bar and runs on macOS 27 or later. I can give the same shortcut a key on my [Stream Deck](/research/ambient-computing/stream-deck/).

## Which Sheet?

With one sheet on the desk, there’s very little to do. The app waits for the page to hold still and come into focus, straightens it, and copies a PNG. A little card in the corner shows what I’ve got. The cursor is still in my email.

{{< figure src="desk-view.webp" link="desk-view.webp" width="2574" height="1448" alt="The Link 2 Pro looks down at a yellow notepad above my keyboard. A blue outline follows its four corners, and the viewfinder shows a straightened copy on the right." caption="I left the pad at an angle. The little preview on the right shows how it’ll come out when I paste it." >}}

With two sheets, the larger one gets copied first. If I wanted the other drawing, I press the same shortcut again while the card is up. Both copies come from the same photograph. I can pick up the paper as soon as I see the first one.

Sometimes all I want is one drawing in the corner of a page. I can open that photograph in the viewfinder, draw around the bit I want, or drag a corner if the app missed the edge of the paper. There’s also an Ink setting that leaves just the strokes on a transparent background.

## Which Camera?

On a Mac with a **12MP Center Stage camera** that supports **Desk View**, macOS supplies a corrected overhead view. Off The Desk takes its picture straight from that feed. On my MacBook I can put the paper just past the palm rest and tilt the lid until the whole sheet is in view. [Apple’s Desk View compatibility list](https://support.apple.com/en-us/121541).

At my desk the MacBook lid is closed, so I use an Insta360 Link 2 Pro. The app can remember two positions for the gimbal. I frame my paper and save it as **Desk**, then frame myself and save that as **Face**. I can leave the camera pointed at the paper between calls. When a call starts using the camera, it turns back to me.

{{< figure src="face-view.webp" link="face-view.webp" width="2574" height="1448" loading="lazy" alt="The Off The Desk viewfinder in Face mode shows me sitting at my desk with the bookshelves behind me." caption="Same camera, a few seconds later. This is the position I saved for calls." >}}

The same controls support the Insta360 Link 2. I’ve checked the movement on my Link 2 Pro. The [bracket I designed for the ScreenBar Halo](/project-humane/deskcam-bracket/) lets mine look under the lamp.

<!-- Add a native capture demo here when available: copy a sheet from the desk, choose the second sheet, and paste it into the original app. -->
