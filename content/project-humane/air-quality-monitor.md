---
title: Air Quality Monitor
date: 2026-12-03
description: "A wall-mounted Sensirion SEN66 monitor that reads the studio's air and says what to do about it."
project:
  year: 2026
  category: /project-humane
  description: "A printed box on the Study wall that reads carbon dioxide, particles, and fumes, and says when to open a door."
  image: /visuals/project-thumbs/proj_air_quality_monitor.png
---

Our studio in Rome has sub-par ventilation, so I built a small air monitor for the Study, the room where Ludo and I have our desks and where the Bambu A1 mini prints. (The other room has a resin printer, which is significantly more toxic.) It's a Sensirion SEN66 sensor and an Adafruit ESP32 Feather V2 in a printed two-piece case, and it reports to Home Assistant over Wi-Fi.

{{< figure src="/visuals/project-humane/air-quality-monitor/2026-12-03-on-the-wall.jpg" class="plain" alt="A small white printed box on a textured white wall, its face cut with horizontal slots of different widths and a USB-C cable hanging straight down from its base. A white sculpture stands to its left and a HomePod to its right." caption="On the Study wall." >}}

I try to air the studio out whenever I print or do something else that makes the air bad, but I'd like to know when it really needs it, and for how long. This box tells me. Of everything it measures, two things are the real reason for it: the fine particles in a room we share with a printer, and the CO<sub>2</sub> that builds up when the Study gets stuffy.

## What It Measures

The SEN66 is an incredible sensor (and it's priced like one: €55.06 from DigiKey Italia). In one small box with its own fan, it measures CO<sub>2</sub> with infrared light and a microphone, counts particles with a laser, and reads VOC and NO<sub>x</sub> with a metal-oxide sensor, along with temperature and humidity.

Every 60 seconds (configurable), it reports nine values: CO<sub>2</sub>, particulate matter in four sizes (PM1, PM2.5, PM4, and PM10), temperature, humidity, and the VOC and NO<sub>x</sub> indices. In the studio's Home Assistant, they arrive as one device.

The VOC and NO<sub>x</sub> readings are indices, not concentrations. They adapt to the room and take hours to settle, so they say when the air has changed rather than what's in it. The CO<sub>2</sub> sensor calibrates itself too, which needs it running all the time and a window opened about once a week.

## What the Readings Say

Nine numbers a minute is a lot of numbers, and most of them mean little on their own. Is 900 ppm bad? (No.) So the [studio brain](/research/ambient-computing/studio-brain/), the small service that runs our studio, reads them together and puts one word on the [wall screen](/research/ambient-computing/wall-screen/).

### The Word

The word comes from CO<sub>2</sub>, since that's how the air changes with the people in it: **Fresh** under 1,000 ppm, **Stuffy** up to 1,500, and **Stale** above. When fine particles or fumes run high, the word becomes **Particles** or **Fumes**, unless the air is already Stale, which wins.

CO<sub>2</sub>, PM2.5, and the two indices each have three zones, and only the third, High, can alert, after 10 minutes with someone in the room:

| Reading | Where it should be | In between | High |
| --- | --- | --- | --- |
| CO<sub>2</sub>, ppm | Fresh, under 1,000 | Stuffy, 1,000–1,500 | Stale, from 1,500 |
| PM2.5, µg/m³ | Clean, under 15 | Raised, 15–55.5 | High, from 55.5 |
| VOC index | Usual, under 150 | Raised, 150–250 | High, from 250 |
| NO<sub>x</sub> index | Usual, under 20 | Raised, 20–150 | High, from 150 |

Most of the lines aren't mine. [Germany's Federal Environment Agency](https://doi.org/10.1007/s00103-008-0707-2) calls CO<sub>2</sub> under 1,000 ppm hygienically unremarkable and says to air a room above it, and [Britain's Health and Safety Executive](https://www.hse.gov.uk/ventilation/using-co2-monitors.htm) treats a room that stays above 1,500 as poorly ventilated. For PM2.5, 15 µg/m³ is the [WHO's guideline](https://www.who.int/publications/i/item/9789240034228) for a day's average, and 55.5 is where the [US EPA's Air Quality Index](https://document.airnow.gov/technical-assistance-document-for-the-reporting-of-daily-air-quailty.pdf) turns Unhealthy. For the two indices, Sensirion's own notes suggest switching on a purifier at 150 for [VOC](https://sensirion.com/media/documents/02232963/6294E043/Info_Note_VOC_Index.pdf) and 20 for [NO<sub>x</sub>](https://sensirion.com/media/documents/9F289B95/6294DFFC/Info_Note_NOx_Index.pdf), so that's where Raised begins; High sits further up, at 250 and 150. NO<sub>x</sub> never alerts, since nothing in the studio burns.

### The Fix

A word says how much. It doesn't say what to do, and the obvious fix can make things worse: opening a door helps only when the air outside is cleaner than the room. So for every High reading, the studio names a likely cause and the fix that helps:

| Word | Likely cause | Fix |
| --- | --- | --- |
| Stale | People, with everything shut | Air it out |
| Stale | People, with particles high outside | Air it briefly |
| Particles | Coming in through an open door | Shut it |
| Particles | From inside, and outside is cleaner | Air it out |
| Particles | From inside, and outside is no cleaner | Don't air it |
| Fumes | Something in the room, not people: CO<sub>2</sub> is flat | Air it out |

The cause comes first from what the studio knows (which doors are open, whether someone's in), then from how the readings move together, and it's always worded as likely. Only outside air lowers CO<sub>2</sub>, so Stale always gets air, even when the city is dusty. Briefly, then.

To know whether outside is cleaner, the studio reads the city's particles every hour from [Open-Meteo](https://open-meteo.com/en/docs/air-quality-api), which serves the [Copernicus Atmosphere Monitoring Service](https://atmosphere.copernicus.eu/) model. Outside counts as cleaner when it's under the High line and under half the room's reading. One evening this week, the Study read 257 µg/m³ with every door shut, while the model put the city at 44. From inside, cleaner outside: Air it out.

### What It Learns About the Room

While CO<sub>2</sub> climbs with the doors shut, the studio works out when the air will turn Stale ("Stale by about 12:25 at this rate"). After a Stale spell, while a door is open, it says when the air will be Fresh again ("Fresh in about 7 min").

Both come from the room's own numbers. The studio measures how fast CO<sub>2</sub> climbs with someone in, and how fast the studio clears: every night with everything shut, CO<sub>2</sub> falls back toward the outside level, and the rate of that fall says how leaky the place is. So far, with everything shut, the studio swaps half its air every 78 minutes. (That's one night's worth. Ask me again in a month.)

Two more numbers never alert. **Breathed air** is the share of each breath that someone has already breathed: CO<sub>2</sub> above the outside level, divided by 380, after [Rudnick and Milton (2003)](https://stacks.cdc.gov/view/cdc/192288). At 1,000 ppm, that's 1.5%; at Stale, 2.8%. And since the WHO writes its particle guidelines for averages, 15 µg/m³ for a day and 5 for a year, the studio keeps PM2.5's average for the day and the year, with the [EU's limit](https://eur-lex.europa.eu/eli/dir/2024/2881/oj) of 10 from 2030 beside the second.

There's no single score out of 100. An average hides the one reading that's bad, and the word already names it.

## The Enclosure

The case follows the [Project Humane](/project-humane/) design language, whose short version is *clearly engineered, but visibly made*: plain matte plastic, a shape that shows how it goes together, and marks cut into the material instead of printed on it.

The grille is the Project Humane mark, "PH" as a short Code 128 barcode, turned on its side. Its bars run down the face as 0.4 mm grooves, and only the ones over the sensor's air paths go all the way through: the fan's exhaust at the top and the inlets at the bottom. The vents in the top, bottom, and side are cut from the same bars. The revision is cut into the underside in IBM Plex Mono.

The case stands upright, 45 × 65 × 42.2 mm, and its USB-C cable hangs straight down. Inside, the SEN66 stands on end with its fan at the top, and the Feather stands on its edge beside it. The gap between the two works as a chimney, open from the vents at the bottom to the ones at the top. A foam gasket presses against the sensor's face and keeps its intake apart from its exhaust.

{{< figure src="/visuals/project-humane/air-quality-monitor/2026-12-03-exploded.jpg" alt="Exploded render of the monitor, left to right: the white shell with its slotted face, a gray foam gasket with a square and a round hole, the dark gray SEN66 sensor, the green Feather board with colored leads and two blue resistors, and the pale gray wall tray with two wall screws." caption="From the room to the wall: the shell, the gasket, the SEN66, the Feather with its harness, and the wall tray." >}}

There are no screws in the case, and none in my wall either: the wall tray hangs on Command strips. The electronics slide onto the tray, and the shell snaps over everything. The two latch springs are cut out of the tray, so they bend along the printed layers instead of across them, where printed clips are weakest. To open it, unplug the cable, press the two thumb dishes on the sides, and pull the shell straight off.

## Wiring

The sensor's lead is soldered straight into four holes on the Feather:

| SEN66 pin | Feather V2 hole |
| --- | --- |
| 1 · VDD | 3V |
| 2 · GND | GND |
| 3 · SDA | SDA (GPIO22) |
| 4 · SCL | SCL (GPIO20) |
| 5 · GND, 6 · VDD | None. Trim each lead and cap it separately. |

Two 10 kΩ resistors pull SDA and SCL up to 3V. The Feather has no pull-ups of its own on those pins, and the firmware turns off the ESP32's internal ones. Pins 5 and 6 are joined to 2 and 1 inside the sensor, so two bare ends touching would short the supply.

{{< figure src="/visuals/project-humane/air-quality-monitor/2026-12-03-inside.jpg" alt="Render of the monitor with its shell off: the dark gray SEN66 standing on the wall tray, and beside it the green Feather board on its edge, with two blue resistors soldered across its back." caption="With the shell off: the sensor on its posts and the Feather on its edge, both pull-ups on its flat side." >}}

## Parts

- [Sensirion SEN66](https://sensirion.com/media/documents/FAFC548D/6AC50BC5/PS_DS_SEN6x.pdf) and its six-pin JST GH cable
- [Adafruit ESP32 Feather V2](https://www.adafruit.com/product/5400), without headers
- Two 10 kΩ resistors, ¼ W
- 2 mm adhesive-backed closed-cell foam for the gasket; a 60 × 32 mm scrap is enough
- Command strips for the wall tray, or two Ø4 mm screws with heads up to Ø8.5 mm
- A straight USB-C cable with a plug body up to 8 × 14 mm
- Heat-shrink and Kapton tape

## Print and Build

Print the shell face down and the wall tray back down in PLA or PETG, with 0.20 mm layers, a 0.4 mm nozzle, and no supports. Both fit on one Bambu A1 mini plate. Print the gasket template at actual size and cut the gasket from it.

1. Stick the wall tray to the wall with Command strips, the USB-C notch at the bottom. To screw it instead, use its two holes, 29 mm apart on one vertical line.
2. Slide the Feather into the two guides on the right, USB-C down and its components facing the sensor seat.
3. Push the SEN66 onto its posts, fan up, with the Sensirion lettering toward the Feather.
4. Stick the gasket inside the shell with its round hole at the top.
5. Push the shell toward the wall until both sides click.
6. Plug a straight USB-C cable up through the opening in the bottom.

For the firmware, put the ESPHome config in a folder with a `secrets.yaml` that holds your `wifi_ssid`, `wifi_password`, and `api_noise_key`, then build and flash it:

```sh
esphome run air-quality-monitor.yaml
```

Keep that folder out of paths with spaces. ESP-IDF won't build in one.

{{< resources >}}
- [Shell](/downloads/air-quality-monitor/air-quality-monitor-shell.stl) Print face down.
- [Wall tray](/downloads/air-quality-monitor/air-quality-monitor-wall-tray.stl) Print back down.
- [Enclosure](/downloads/air-quality-monitor/air-quality-monitor.step) Both parts, for editing.
- [Gasket template](/downloads/air-quality-monitor/air-quality-monitor-gasket.pdf) A4, at actual size.
- [ESPHome config](/downloads/air-quality-monitor/air-quality-monitor.yaml) The firmware, secrets kept out.
{{< /resources >}}

## What It Can't Tell

- **The smallest particles:** It counts from 0.3 µm, and most of what an FDM printer gives off is smaller than that ([Azimi et al., 2016](https://pubmed.ncbi.nlm.nih.gov/26741485/)). So it catches only part of what a print adds to the room.
- **The street:** The outside reading is a model on a grid kilometers wide. A monitor outside the window would be the real thing.
- **Damp air:** Particle counters like this one over-read above about 75% humidity ([Jayaratne et al., 2018](https://amt.copernicus.org/articles/11/4883/2018/)), so the studio ignores the particle readings while the Study is that damp.

## Work and Change Log

- 2026-12-03: First version.
