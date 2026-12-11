---
title: Remote AI Speaker
date: 2026-12-07
description: "I’d like a speaker I could carry around the studio and ask where I put things."
draft: true
concept:
  category: /project-humane
  image: /visuals/concepts/2026-12-07-remote-ai-speaker.jpg
  blueprint: /visuals/concepts/2026-12-07-remote-ai-speaker-blueprint.png
---

“Where’s the soldering iron?”

In October I was [wondering if I could just ask the studio](/research/ambient-computing/ask-the-studio/).

I’ve been [cataloging the contents of the drawers](/research/ambient-computing/catalog-by-photo/). I’d like to ask the question wherever I happen to be standing, have the answer read back to me, and see the drawer on the wall screen.

I started by asking Codex if I had enough bits and pieces in my box of electronics to make a Bluetooth microphone. Then there’s the small matter of hearing the answer.

I’m thinking of a little battery-powered speaker I could carry around the studio. So far it exists as a sketch on a piece of yellow paper and a 3D model.

{{< figure src="/visuals/concepts/2026-12-07-remote-ai-speaker.jpg" alt="Two renders of a white cylinder with an orange key, a slotted grille, and a ring of light. The view without the case shows where four speakers, the battery, and the electronics would go." caption="Two renders of the model. Including the rubber foot and the key, it’s 182.2 mm tall and 88 mm in diameter." >}}

## Talking Back

I’d like to hold down the big orange key to talk, or say a wake word if both my hands are busy. I’m designing it around [OpenAI’s Realtime API](https://developers.openai.com/api/docs/guides/realtime/).

I’d also like to be able to interrupt it. Could the microphones pick up my voice while four little loudspeakers a few centimeters away are busily explaining where I put the soldering iron?

## Four Holes

There are 196 holes in the drawing. I need four.

{{< drawing src="/visuals/concepts/2026-12-07-microphones.svg" narrow="/visuals/concepts/2026-12-07-microphones-narrow.svg" toggle="Show the four microphones" alt="A plan of the proposed speaker top. Four microphone openings form a square around the round talk key. The sections show a seal around one opening and black cloth behind another." caption="The top of the speaker as I imagine it. The holes in the drawing are 2 mm across and go through 3 mm of white plastic." >}}

I’d like the dots to go all the way around the key. A piece of black cloth behind the other 192 holes ought to do the trick. Each of the four that matter would need a little seal of its own, right up against the microphone board.

Under the orange disc I’d put a single Cherry MX Silent Red keyboard switch. I’ve been wondering how to hide the screws on the top. (I could, of course, put them on the bottom.)

## Which One of Us Is It Listening To?

The [reSpeaker Flex microphone array](https://wiki.seeedstudio.com/respeaker_flex_xiao_doa_vad/) can tell which direction speech is coming from. I’d like to see that, particularly when there’s more than one of us in the room.

{{< clip src="/visuals/concepts/2026-12-07-remote-ai-speaker-light.mp4" poster="/visuals/concepts/2026-12-07-remote-ai-speaker-light.jpg" alt="A bright spot moves around the steady orange ring below the speaker grille as the simulated voice changes direction." caption="A simulation. The light would bounce off the curved white plastic below the LEDs and come out through a 4 mm gap." >}}

I’m imagining a white ring while the speaker waits for the wake word. As soon as I start talking, the ring would turn orange, with a brighter spot on the side facing me. The spot could fade when I stop. Perhaps two lights going around while the assistant thinks, and a shimmer in time with its voice when it speaks.

The test I have in mind is to walk around the table while the speaker is talking and say “Stop.” I’m curious to see if the light turns toward me. I’m considerably more interested in whether the thing shuts up.

## The Other End

I’d like the speaker to be one of the ways into the studio’s [ambient computing](/research/ambient-computing/) environment, next to the [wall screen](/research/ambient-computing/wall-screen/) and the [Stream Deck](/research/ambient-computing/stream-deck/). On the other end would be either my own agent or [GPT-Live](https://openai.com/index/introducing-gpt-live-1-in-the-api/), with access to the infrastructure I’m working on now: the tools and capabilities throughout the studio, [exposed so any agent can use them](/notes/ship-the-tool-not-the-agent/).

That way the speaker itself stays simple: microphones, a key, a ring of light, and four loudspeakers. Everything else lives in the infrastructure, which is where I think [the work should go](/notes/making-apps-with-ai-is-a-stepping-stone/) anyway. Depending on where I put it, the speaker might one day use the tools in other places too, like at home.

## Work Log

<time datetime="2026-12-07">2026-12-07</time>

- In the latest model, the microphone board and the speakers would go in from underneath. That would let me print the top and the grille in one piece. The slicer’s estimate for all eight parts is just under 21 hours.
- The animation above simulates a voice moving around the speaker. I’d like to see how closely the light could follow an actual person.
- After a few variations on a rectangular box, I sketched [a cylinder on a yellow piece of paper](/visuals/concepts/2026-12-07-remote-ai-speaker-sketch.jpg). One big round key instead of two.
