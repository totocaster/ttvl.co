---
title: Camera Bracket for the ScreenBar Halo
date: 2026-12-10
description: "I designed a bracket to hang my Insta360 Link 2 Pro under the desk lamp on my Studio Display."
draft: true
project:
  year: 2026
  category: /project-humane
  description: "My desk lamp and webcam share one bracket on top of the Studio Display."
  image: /visuals/concepts/2026-12-07-revision-c-assembly.jpg
---

I use my MacBook with the lid closed. There’s a perfectly good place for a webcam on top of the Studio Display, currently occupied by a BenQ ScreenBar Halo. Put a camera on top of the lamp, point it down, and you get a rather nice view of the lamp.

I wanted the same camera to look at me on calls and at the piece of paper I’m drawing on. That took a Mac app, [Off The Desk](/project-humane/off-the-desk/), and one fairly specific piece of plastic.

I designed a bracket that hooks over the display. The original ScreenBar Halo clips to a shelf at the top. The folded magnetic mount from my Insta360 Link 2 Pro screws to the wall below it, so the camera can come off the magnet and the bracket can stay on the display.

{{< figure src="/visuals/concepts/2026-12-07-revision-c-assembly.jpg" alt="The Link 2 Pro hangs beneath the original ScreenBar Halo on an orange bracket. Two tabs straddle the Studio Display’s camera. The turquoise USB cable exits to the right." caption="Revision C, drawn with the camera looking toward the sketch. You can see the Studio Display’s own camera between the two orange tabs." loading="lazy" >}}

<!-- Photograph to add: the printed bracket, camera and Halo on the Studio Display. -->

## The First Print

The first print got three things wrong. The hook was too wide for my display, the shelf ran into the lamp hinge, and the camera head hit the bracket when it turned sideways. Tilting it from the desk to my face had looked fine in the drawing. I’d missed what happened when it panned.

This time I measured the top edge of the display at 19.7 mm. The new hook has a 20.1 mm opening. The lamp gave me a different measurement to work from. It’s 36.5 mm from the inside of its front lip to where the underside starts to drop. The new shelf ends at 32 mm, giving the hinge 4.5 mm of room.

The USB-C socket is on the back of the camera base. Tip the base forward 90° and the socket is on top. With the lamp off, the drawing now lets me plug in the camera and bring it straight onto the magnet. The tight spot is between the elbow and the folded clip. There’s 1 mm in the model. I still need to try my cable. [Link 2 Pro camera diagram](https://onlinemanual.insta360.com/link2pro/en-us/tutorial/overview/appearance).

{{< figure src="/visuals/concepts/2026-12-07-revision-c-cable.jpg" alt="With the lamp and display hidden, the right-angle USB plug sits above the fixed camera base. Its lead passes the right rib and bends down behind the bracket." caption="The cable stays with the base while the head tilts. I’ve hidden the lamp and display in this view so you can follow it around the side." loading="lazy" >}}

## A Little More Plastic

How much would that little plastic shelf bend with the lamp hanging off the front edge? The obvious place to put a brace is also where the camera needs to move.

{{< compare first="/visuals/concepts/2026-12-07-bracket-first-print.jpg" second="/visuals/concepts/2026-12-07-bracket-revision-c.jpg" first-label="First print" second-label="Revision C" ratio="1.52" alt="Front and rear views of the failed first print and Revision C at the same scale" first-alt="The first print has a long lamp shelf, a wide display hook and a tapered screw recess." second-alt="Revision C has a taller camera opening, a shorter lamp shelf, long side ribs, and a flat-bottomed recess for the screw head." caption="Both brackets are drawn at the same scale. Drag the divider and watch the space under the lamp shelf." >}}

The folded clip is 42 mm wide and 14 mm thick. That gave me room for a 4.2 mm rib on either side, with 2.8 mm left between each rib and the clip. This time the model checks pan and tilt together. At its closest, the moving camera arm clears the bracket by 3.6 mm. I’m still working from an estimate of where the tilt hinge sits.

Within Revision C, adding the ribs reduced the simulated flex under the combined lamp and camera load by about 61%. That calculation assumes solid plastic and holds the feet still. On the desk, the feet have to stay put on their own.

I printed Revision C on its back on the A1 mini, with six walls and supports under the overhangs. Bambu Studio put it at just over two hours and 60 g of PLA. A few dimensions still needed work when I tried the print, so I made them editable in Fusion and Blender.

## Where the Paper Is

Straight down, as it turns out, is where the foot of the display is. To see the sketch, the camera needs to tilt toward me. In this drawing it’s 28° from vertical, with the middle of an A4 sheet 29.5 cm in front of the glass.

{{< drawing src="/visuals/concepts/2026-12-07-desk-view.svg" narrow="/visuals/concepts/2026-12-07-desk-view-narrow.svg" states="Sketch, Straight down" states-label="Camera" alt="The drawing shows the whole sheet in the frame at 28 degrees from vertical. Pointing straight down centers the view on the display stand and cuts off most of the paper." caption="The same sheet of A4 at both angles. The grid is there so I can see what happens to a square." >}}

## Adjusting the Bracket

{{< drawing src="/visuals/concepts/2026-12-07-bracket-parameters.svg" narrow="/visuals/concepts/2026-12-07-bracket-parameters-narrow.svg" alt="The bracket is orange. The display and folded clip are gray. The side section shows a 32 mm lamp seat, 90.5 mm above the display, and a 20.1 mm jaw. The top section shows a 42 mm folded clip inside a 56 mm bracket, with 2.8 mm of clearance on each side." caption="The names are the ones in Fusion’s Change Parameters window. The 2.8 mm gap is on each side of the clip." >}}

In Blender, I can give the hook a little more room by changing one number. Taking `jawPlay` from 0.4 to 0.8 mm adds 0.2 mm on each side of the display. Select the bracket and open **Modifiers → Monitor**. The first edit in the guide walks through it.

{{< figure src="/visuals/concepts/2026-12-07-bracket-assembly-cutaway.png" link="https://ttvl-websites.fra1.cdn.digitaloceanspaces.com/ttvl.co/downloads/desk-camera-blender-parameters.093dcd52f8.pdf#page=18" width="1060" height="750" loading="lazy" alt="The orange bracket holds the lamp above the camera on the gray display. A cut through the bracket shows the narrow screw hole and the wider pocket at the back." caption="The screw goes in from the back. Its 9 mm head sits in a 10 mm pocket, with 3.2 mm of plastic between the head and the camera clip. Open the figure for a closer look on page 18." >}}

{{< resources >}}
- [Revision C drawings and full-size fit template (PDF)](/downloads/desk-camera-revision-c.pdf) Print at 100% to compare the outline with your display and lamp.
- [Editable Revision C bracket for Blender](/downloads/desk-camera-revision-c.blend) Open in Blender 5.2 LTS.
- [Illustrated guide to the Fusion parameters (PDF)](/downloads/desk-camera-fusion-parameters.pdf) Each drawing shows where a measurement starts and ends.
- [Rendered Blender parameter guide](https://ttvl-websites.fra1.cdn.digitaloceanspaces.com/ttvl.co/downloads/desk-camera-blender-parameters.093dcd52f8.pdf) Page 2 walks through the first edit. The index links each measurement to its render.
{{< /resources >}}

## Work Log

<time datetime="2026-12-09">2026-12-09</time>

- Measured the display edge, the Halo hinge relief and the folded camera clip after the first print failed.
- Sent Revision C to the printer on textured PEI. On the drawing, the 9.5 mm front tabs leave 2.5 mm between their tips and the active image on my display.

<time datetime="2026-12-08">2026-12-08</time>

- The back of the first bracket grew from 49 to 52 mm in the model. The smallest gap between the camera head and the bracket during the simulated tilt was 9 mm.
- Bambu Studio estimated 55.6 g of PETG and 2 hours and 12 minutes for that version. That was about 15 g and 23 minutes extra.
- Back to the compact design, with the USB-C socket facing up. The tricky bit was getting the right-angle plug past the lip.

<time datetime="2026-12-07">2026-12-07</time>

- In the first drawing the camera was between the light and the paper. What if the camera sat farther back and the lamp a little farther forward?
