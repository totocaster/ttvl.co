---
title: Desk Camera for Sketches
date: 2026-12-07
lastmod: 2026-12-10
description: "I’d like to take a screenshot of my desk."
draft: true
concept:
  category: /project-humane
  description: "I keep thinking there ought to be a keyboard shortcut for photographing a piece of paper."
  image: /visuals/concepts/2026-12-07-revision-c-assembly.jpg
  blueprint: /visuals/concepts/2026-12-07-desk-camera-blueprint.png
---

While trying to explain to Codex what I had in mind for the [Remote AI Speaker](/concepts/remote-ai-speaker/), I drew this on a piece of paper and took a photograph of it with my iPhone.

{{< figure src="/visuals/concepts/2026-12-07-remote-ai-speaker-sketch.jpg" class="portrait" alt="My sketch on a yellow sheet of ruled paper. A side view shows where the microphones, speakers, electronics, and batteries would go. A much smaller drawing shows the whole thing." caption="This is about as elaborate as the drawing needed to be." >}}

What I’d like to do is leave the paper where it is, press a key on the [Stream Deck](/research/ambient-computing/stream-deck/), and paste the drawing into Codex. Or Claude. Or an email to someone.

Which is why I’d like the photograph to end up on the clipboard. I’ll decide where it goes.

I’m wondering if I could use the same webcam for this and for video calls. I’ve printed one bracket that didn’t fit, sent a second one to the printer, and made a browser mock-up of the Mac app.

## DeskCam

What if there are two pieces of paper on my desk?

That’s where a little menu bar app might come in handy. I’m calling it DeskCam for now. A click on the icon would show me what the camera sees. In Webcam mode, presumably, me. Switching to Desk would point the camera down and give me three ways of taking a picture.

{{< clip src="https://ttvl-websites.fra1.cdn.digitaloceanspaces.com/ttvl.co/visuals/concepts/2026-12-07-deskcam.a9939f6206.mp4" poster="/visuals/concepts/2026-12-07-deskcam.jpg" alt="A browser mock-up shows three possible captures, the sheet with the lamp on it, part of the chair, and the whole desk." caption="The view in the mock-up is an AI-generated still. The little window that keeps popping up shows what I’d get on the clipboard." >}}

Return for the whole picture. R for the familiar crosshairs to draw a rectangle around the bit I want. The one I’m interested in is P, for Paper.

Say I want to send you the drawing of the lamp. Ideally, all I’d have to do is click somewhere on that sheet. The Mac could use the four corners of the paper to crop and straighten the photograph. If it got a corner wrong, I could drag it into place first.

{{< deskcam-paper >}}

Apple’s Vision framework found five rectangles in this picture. Three of them were in the drawing of the chair. Throwing out any rectangle that fits entirely inside another leaves exactly the two I want.

I wonder how long it’ll take me to put a Post-it on a sheet of A4.

As soon as the PNG is on the clipboard, I’d like the camera window to go away. If I was halfway through writing you an email, my next keystroke should be Command-V.

## The Lamp Is in the Way

I use my MacBook with the lid closed. There’s a perfectly good place for a webcam on top of the Studio Display, currently occupied by a BenQ ScreenBar Halo. Put a camera on top of the lamp, point it down, and you get a rather nice view of the lamp.

What if the camera hung underneath the lamp? The lamp clips to the shelf at the top. The camera’s folded magnetic mount screws to the wall below it. I can take the camera off the magnet and leave the bracket on the display.

{{< figure src="/visuals/concepts/2026-12-07-revision-c-assembly.jpg" alt="The Link 2 Pro hangs beneath the original ScreenBar Halo on an orange bracket. Two tabs straddle the Studio Display’s camera. The turquoise USB cable exits to the right." caption="Revision C, drawn with the camera looking toward the sketch. You can see the Studio Display’s own camera between the two orange tabs." loading="lazy" >}}

The first print got three things wrong. The hook was too wide for my display, the shelf ran into the lamp hinge, and the camera head hit the bracket when it turned sideways. Tilting it from the desk to my face had looked fine in the drawing. I’d missed what happened when it panned.

This time I measured the top edge of the display at 19.7 mm. The new hook has a 20.1 mm opening. The lamp gave me a different measurement to work from. It’s 36.5 mm from the inside of its front lip to where the underside starts to drop. The new shelf ends at 32 mm, giving the hinge 4.5 mm of room.

The [USB-C socket](https://onlinemanual.insta360.com/link2pro/en-us/tutorial/overview/appearance) is on the back of the camera base. Tip the base forward 90° and the socket is on top. With the lamp off, the drawing now lets me plug in the camera and bring it straight onto the magnet. The tight spot is between the elbow and the folded clip. There’s 1 mm in the model. I still need to try my cable.

{{< figure src="/visuals/concepts/2026-12-07-revision-c-cable.jpg" alt="With the lamp and display hidden, the right-angle USB plug sits above the fixed camera base. Its lead passes the right rib and bends down behind the bracket." caption="The cable stays with the base while the head tilts. I’ve hidden the lamp and display in this view so you can follow it around the side." loading="lazy" >}}

## A Little More Plastic

How much would that little plastic shelf bend with the lamp hanging off the front edge? The obvious place to put a brace is also where the camera needs to move.

{{< compare first="/visuals/concepts/2026-12-07-bracket-first-print.jpg" second="/visuals/concepts/2026-12-07-bracket-revision-c.jpg" first-label="First print" second-label="Revision C" ratio="1.52" alt="Front and rear views of the failed first print and Revision C at the same scale" first-alt="The first print has a long lamp shelf, a wide display hook and a tapered screw recess." second-alt="Revision C has a taller camera opening, a shorter lamp shelf, long side ribs, and a flat-bottomed recess for the screw head." caption="Both brackets are drawn at the same scale. Drag the divider and watch the space under the lamp shelf." >}}

The folded clip is 42 mm wide and 14 mm thick. That gave me room for a 4.2 mm rib on either side, with 2.8 mm left between each rib and the clip. This time the model checks pan and tilt together. At its closest, the moving camera arm clears the bracket by 3.6 mm. I’m still working from an estimate of where the tilt hinge sits.

Within Revision C, adding the ribs reduced the simulated flex under the combined lamp and camera load by about 61%. That calculation assumes solid plastic and holds the feet still. On the desk, the feet have to stay put on their own.

I sent the whole bracket to the A1 mini lying on its back, with six walls and supports under the overhangs. Bambu Studio put it at just over two hours and 60 g of PLA. There are still a few dimensions I want to change after trying the print. I’ve made those editable in Fusion and Blender.

{{< drawing src="/visuals/concepts/2026-12-07-bracket-parameters.svg" narrow="/visuals/concepts/2026-12-07-bracket-parameters-narrow.svg" alt="The bracket is orange. The display and folded clip are gray. The side section shows a 32 mm lamp seat, 90.5 mm above the display, and a 20.1 mm jaw. The top section shows a 42 mm folded clip inside a 56 mm bracket, with 2.8 mm of clearance on each side." caption="The names are the ones in Fusion’s Change Parameters window. The 2.8 mm gap is on each side of the clip." >}}

[Illustrated guide to the Fusion parameters (PDF)](/downloads/desk-camera-fusion-parameters.pdf) · [Dimension drawings and full-size fit template (PDF)](/downloads/desk-camera-revision-c.pdf)

In Blender, I can give the hook a little more room by changing one number. Taking `jawPlay` from 0.4 to 0.8 mm adds 0.2 mm on each side of the display. That’s the first edit in the guide.

{{< figure src="/visuals/concepts/2026-12-07-bracket-assembly-cutaway.png" link="https://ttvl-websites.fra1.cdn.digitaloceanspaces.com/ttvl.co/downloads/desk-camera-blender-parameters.093dcd52f8.pdf#page=18" width="1060" height="750" loading="lazy" alt="The orange bracket holds the lamp above the camera on the gray display. A cut through the bracket shows the narrow screw hole and the wider pocket at the back." caption="The screw goes in from the back. Its 9 mm head sits in a 10 mm pocket, with 3.2 mm of plastic between the head and the camera clip. Open the figure for a closer look on page 18." >}}

{{< resources >}}
- [Editable Blender bracket](/downloads/desk-camera-revision-c.blend) Open in Blender 5.2 LTS.
- [Rendered Blender parameter guide](https://ttvl-websites.fra1.cdn.digitaloceanspaces.com/ttvl.co/downloads/desk-camera-blender-parameters.093dcd52f8.pdf) Page 2 walks through the first edit. The index links each measurement to its render.
{{< /resources >}}

## Where the Paper Is

Straight down, as it turns out, is where the foot of the display is. To see the sketch, the camera needs to tilt toward me. In this drawing it’s 28° from vertical, with the middle of an A4 sheet 29.5 cm in front of the glass.

{{< drawing src="/visuals/concepts/2026-12-07-desk-view.svg" narrow="/visuals/concepts/2026-12-07-desk-view-narrow.svg" states="Sketch, Straight down" states-label="Camera" alt="The drawing shows the whole sheet in the frame at 28 degrees from vertical. Pointing straight down centers the view on the display stand and cuts off most of the paper." caption="The same sheet of A4 at both angles. The grid is there so I can see what happens to a square." >}}

I’d still like the Stream Deck key for the days when there’s only one sheet of paper on my desk. It would pause tracking, point the camera at the desk, wait for the paper to come into focus, take the picture, and put the camera back where it was. I’d leave the camera alone if I’m on a call and the clipboard alone if anything goes wrong.

What if I want just the chair, without the other little drawings on the same sheet? My selection wouldn’t have the edges of the paper to go by. One thing I’d like to try is photographing a rectangular desk mat once and marking its four corners. I could then straighten the whole desk before selecting any part of it. If I tilted the display, I’d have to do it again.

If I ever build this, the first thing I’d photograph is a sheet of squared paper. Then I’d point the camera at myself, put the Mac to sleep, wake it up, and try again. Does the camera remember where the desk is? Are the squares still square?

## Work Log

<time datetime="2026-12-09">2026-12-09</time>

- Measured the display edge, the Halo hinge relief and the folded camera clip after the first print failed.
- Sent Revision C to the printer on textured PEI. The 9.5 mm front tabs leave 2.5 mm between their tips and the active image on my display.


<time datetime="2026-12-08">2026-12-08</time>

- Three layouts for the menu bar app. In the mock-up above, the controls are all in one row along the top, out of the picture.
- The browser mock-up uses the corners Vision found in a single still. It can straighten either sheet. There’s also an option to mark the four corners by hand. I’m curious how well this would work on a live feed.
- The back of the bracket grew from 49 to 52 mm in the model. The smallest gap between the camera head and the bracket during the simulated tilt was 9 mm.
- Bambu Studio estimates 55.6 g of PETG and 2 hours and 12 minutes for the reinforced version. That’s about 15 g and 23 minutes extra.
- Back to the compact design, with the USB-C socket facing up. The tricky bit is getting the right-angle plug past the lip.

<time datetime="2026-12-07">2026-12-07</time>

- In the first drawing the camera was between the light and the paper. What if the camera sat farther back and the lamp a little farther forward?
