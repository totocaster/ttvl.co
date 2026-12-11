---
title: Remote AI Speaker
date: 2026-12-07
description: "I’d like a speaker that listens and talks, and reaches the tools wherever I put it."
concept:
  category: /project-humane
  image: /visuals/concepts/2026-12-07-remote-ai-speaker.jpg
  blueprint: /visuals/concepts/2026-12-07-remote-ai-speaker-blueprint.png
---

“Where’s the soldering iron?”

In October I was [wondering if I could just ask the studio](/research/ambient-computing/ask-the-studio/). I’ve been [cataloging the contents of the drawers](/research/ambient-computing/catalog-by-photo/), and I’d like to ask the question wherever I happen to be standing, have the answer read back to me, and see the drawer on the [wall screen](/research/ambient-computing/wall-screen/).

The speaker would only listen and talk. Whatever answers sits on the other end: an agent, my own or [GPT-Live](https://openai.com/index/introducing-gpt-live-1-in-the-api/), reaching the tools of the place through [one universal protocol](/notes/making-apps-with-ai-is-a-stepping-stone/). In the studio, that’s the drawer catalog, the lights, the wall screen, and the [air quality monitor](/project-humane/air-quality-monitor/). Take the speaker home, and it would reach the tools there instead.

{{< drawing src="/visuals/concepts/2026-12-07-speaker-system.svg" narrow="/visuals/concepts/2026-12-07-speaker-system-narrow.svg" alt="A system diagram. The speaker, which listens and talks, exchanges voice with an agent, my own or GPT-Live. Through one protocol, the agent reaches four tools in the studio: the drawer catalog, the lights, the wall screen, and the air quality monitor. A dashed line marks the same protocol reaching the tools at home, which aren't connected yet." caption="Everything to the right of the speaker is [infrastructure](/notes/ship-the-tool-not-the-agent/). Home is dashed because nothing there is connected yet." >}}

I’m thinking of a little battery-powered speaker I could carry around. So far it exists as a sketch on a piece of yellow paper and a 3D model.

{{< figure src="/visuals/concepts/2026-12-07-remote-ai-speaker.jpg" alt="Two renders of a white cylinder with an orange key, a slotted grille, and a ring of light. The view without the case shows where four speakers, the battery, and the electronics would go." caption="Two renders of the model. Including the rubber foot and the key, it’s 182.2 mm tall and 88 mm in diameter." >}}

## Talking Back

I’d like to hold down the big orange key to talk, or say a wake word if both my hands are busy. I’m designing it around [OpenAI’s Realtime API](https://developers.openai.com/api/docs/guides/realtime/).

I’d also like to be able to interrupt it. Could the microphones pick up my voice while four little loudspeakers a few centimeters away are busily explaining where I put the soldering iron? The microphone array is meant to cancel the speaker’s own voice. That’s one of the first things I’d test.

## Which One of Us Is It Listening To?

The [reSpeaker Flex microphone array](https://wiki.seeedstudio.com/respeaker_flex_xiao_doa_vad/) can tell which direction speech is coming from. I’d like to see that, particularly when there’s more than one of us in the room.

{{< clip src="/visuals/concepts/2026-12-07-remote-ai-speaker-light.mp4" poster="/visuals/concepts/2026-12-07-remote-ai-speaker-light.jpg" alt="A bright spot moves around the steady orange ring below the speaker grille as the simulated voice changes direction." caption="A simulation. The light would bounce off the curved white plastic below the LEDs and come out through a 4 mm gap." >}}

I’m imagining a white ring while the speaker waits for the wake word. As soon as I start talking, the ring would turn orange, with a brighter spot on the side facing me. The spot could fade when I stop. Perhaps two lights going around while the assistant thinks, and a shimmer in time with its voice when it speaks.

{{< figure src="/visuals/concepts/2026-12-07-remote-ai-speaker-modes.jpg" alt="Four renders of the speaker side by side. The first has a white ring; the other three have orange rings, brighter on one side in the second." caption="Waiting for the wake word, listening, thinking, and speaking." >}}

The test I have in mind is to walk around the table while the speaker is talking and say “Stop.” I’m curious to see if the light turns toward me. I’m considerably more interested in whether the thing shuts up.

## Design

I started by asking Codex if I had enough bits and pieces in my box of electronics to make a Bluetooth microphone. Then there’s the small matter of hearing the answer.

After a few variations on a rectangular box, I [sketched a cylinder](/visuals/concepts/2026-12-07-remote-ai-speaker-sketch.jpg). A cylinder has no front, which suits something that listens, lights up, and talks all the way around. One big round key instead of two.

There are 196 holes in the top. I need four.

{{< drawing src="/visuals/concepts/2026-12-07-microphones.svg" narrow="/visuals/concepts/2026-12-07-microphones-narrow.svg" toggle="Show the four microphones" alt="A plan of the proposed speaker top. Four microphone openings form a square around the round talk key. The sections show a seal around one opening and black cloth behind another." caption="The top of the speaker as I imagine it. The holes in the drawing are 2 mm across and go through 3 mm of white plastic." >}}

I’d like the dots to go all the way around the key. A piece of black cloth behind the other 192 holes ought to do the trick. Each of the four that matter would need a little seal of its own, right up against the microphone board. Under the orange disc I’d put a single Cherry MX2A Silent Red keyboard switch, so pressing it doesn’t click into the microphones right next to it.

I wondered for a while how to hide the screws on the top. In the end, I put them on the bottom. Everything goes in from underneath, so the top and the grille print in one piece, and the only screws that show are four in the rubber foot. The 4 mm gap the light comes out of goes all the way around, so it can also let in dust and splashes.

| Part | What it does |
|---|---|
| reSpeaker Flex XVF3800 with a XIAO ESP32S3 | Four microphones, the direction of a voice, and the light |
| Four PUI AS03604AR speakers | The voice |
| Cherry MX2A Silent Red | The talk key |
| A 24-pixel Adafruit ring | The ring of light |
| Protected Tenergy 31445 pack and an AmpRipper 4000 | Battery and power, charged over USB-C at the back |

## Work Log

<time datetime="2026-12-07">2026-12-07</time>

- In the latest model, the microphone board and the speakers would go in from underneath. That would let me print the top and the grille in one piece. The slicer’s estimate for all eight parts is just under 21 hours.
- The animation above simulates a voice moving around the speaker. I’d like to see how closely the light could follow an actual person.
- After a few variations on a rectangular box, I sketched [a cylinder on a yellow piece of paper](/visuals/concepts/2026-12-07-remote-ai-speaker-sketch.jpg). One big round key instead of two.
