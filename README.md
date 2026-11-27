# Rocket Lab

**Interactive simulations that explain how rockets work, built for students who are not aerospace engineers.**

Rocket Lab is a single web page with 15 classroom animations covering rocket propulsion, sizing and staging. Instructors can pause, step through and scrub each animation while explaining it, and every readout updates frame by frame. It works in 15 languages and is designed to be digitally accessible.

![Rocket Lab overview](media/thumbnail.jpg)

Conceived by **Raafat Zaini** for *ISAT 483 Space Futures* at James Madison University. Developed with Claude. Free for educators and curious learners.

## Open it

- **Online:** enable GitHub Pages for this repository (see [Publish with GitHub Pages](#publish-with-github-pages)), then open `https://<your-username>.github.io/rocket-lab/`.
- **Offline:** download `index.html` and open it in any modern browser. Nothing to install. An internet connection is only needed for the web fonts; without it the page falls back to system fonts.

## What's inside

| # | Simulation | What students see |
|---|---|---|
| 1 | On the pad | Force balance before and at lift-off: thrust, weight, pad support, hold-down clamps |
| 2 | Lift-off race | Three rockets with different thrust-to-weight ratios |
| 3 | Burning mass | Acceleration rises as propellant burns; throttling to limit g-load |
| 4 | Max Q | Dynamic pressure peaks as speed rises and air thins |
| 5 | Rocket equation | Δv against mass ratio for two exhaust velocities |
| 6 | Δv budget | Can one stage reach orbit? Hop, LEO and lunar transfer targets |
| 7 | Staging | One stage versus two stages with the same propellant and structure |
| 8 | Stage separation | MECO, separation, ullage and ignition, plus four failure scenarios |
| 9 | Nozzle | Area ratio, thrust coefficient, sea level versus vacuum, flow separation |
| 10 | Mass budget | Payload, inert mass and propellant |
| 11 | Tank & MEOP | Pressure-fed versus pump-fed tank wall mass |
| 12 | Booster landing | Landing-burn timing on a droneship or tower, with force balance |
| 13 | Ship catch | Starship belly-flop, flip and tower catch; belly versus tail-first |
| 14 | Orbit insertion | Circular, elliptical, sub-orbital and escape trajectories to scale |
| 15 | Keeping orbit | Orbital decay from drag, solar activity and reboost burns |

Each tab includes a "Point out" note for instructors with discussion prompts.

## Languages

English, العربية (Arabic), 中文 (Simplified Chinese), Español, Français, Deutsch, 日本語, 한국어, Português, Italiano, हिन्दी (Hindi), Bahasa Indonesia, Türkçe, Русский and فارسی (Farsi).

The page follows the browser's language on first visit and remembers the reader's choice. Arabic and Farsi switch the whole layout to right-to-left.

The translations have not yet been reviewed by native-speaking physics teachers. Corrections are very welcome; see [Contributing translations](#contributing-translations).

## Accessibility

- Every tab, button, slider and select works from the keyboard. Arrow keys move between tabs.
- Each animation has a text description for screen readers, and step changes are announced.
- Colour contrast meets WCAG 2.1 AA in light and dark mode.
- The page passes an automated axe-core audit with no violations in all 15 languages.
- **Keyboard shortcuts** (when the animation has focus): <kbd>Space</kbd> play or pause · <kbd>←</kbd> <kbd>→</kbd> step · <kbd>Shift</kbd>+<kbd>←</kbd> <kbd>→</kbd> fine scrub · <kbd>Home</kbd> back to start · <kbd>1</kbd>–<kbd>9</kbd>, <kbd>0</kbd> switch tab · <kbd>F</kbd> full screen

**Known limitations:** text drawn inside the animations does not grow with browser text zoom (page zoom works), and the lab has not yet been tested with a real screen reader user.

## Overview videos

| Video | Files |
|---|---|
| English narration (1 min 43 s) | `media/video-en/Rocket_Lab_Overview.mp4` with English and Arabic captions (`.srt`, `.vtt`) and a transcript |
| Arabic narration (2 min 44 s) | `media/video-ar/Rocket_Lab_Overview_AR.mp4` with Arabic captions and a transcript |

## Publish with GitHub Pages

1. Push this folder to a GitHub repository (for example `rocket-lab`).
2. In the repository, go to **Settings → Pages**.
3. Under **Build and deployment**, choose **Deploy from a branch**, select `main` and `/ (root)`, then **Save**.
4. After a minute the lab is live at `https://<your-username>.github.io/rocket-lab/`.

For an LMS such as Canvas, add the Pages link as an **External URL** that opens in a new tab. Some LMS file previews block JavaScript, so uploading `index.html` as a file will not run the simulations.

## Repository layout

```
index.html        The finished lab: one self-contained file (open this)
src/orig.html     English source of the lab (all simulations, styles and logic)
src/dict.json     Translations: one dictionary per language, keyed by English text
src/build.py      Builds index.html from orig.html + dict.json
media/            Thumbnail and overview videos with captions and transcripts
LICENSE           Full text of CC BY-NC-SA 4.0
CITATION.cff      How to cite Rocket Lab
```

## Building from source

`index.html` is generated, so edit the files in `src/` and rebuild. You need Python 3 only.

```bash
cd src
python3 build.py dict.json ../index.html
```

## Contributing translations

Translations live in `src/dict.json`. Each language is an object whose keys are the exact English strings and whose values are the translations.

- Numbers inside strings are written as placeholders `{0}`, `{1}`, …, filled in at run time. Keep every placeholder in your translation.
- Keep SI unit symbols (m/s, km, kPa) unless your language normally writes them differently (Russian uses м/с, км).
- To fix a translation, edit the value, rebuild and open `index.html` to check it.
- To add a language, copy an existing language block, translate the values, and add the language to `LANGS`, `LFONT` (if it needs a special font) and the `<select id="lang">` options in `src/build.py`.

Please open an issue or pull request with corrections.

## Licence

© 2026 Raafat Zaini. Rocket Lab is licensed under the [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International licence](https://creativecommons.org/licenses/by-nc-sa/4.0/) (CC BY-NC-SA 4.0).

You are free to share and adapt it for **non-commercial** purposes, as long as you **give credit** and **share your adaptations under the same licence**. The full legal text is in [LICENSE](LICENSE).

**Suggested credit:** *Rocket Lab* by Raafat Zaini, conceived for ISAT 483 Space Futures, James Madison University. Licensed under CC BY-NC-SA 4.0.

The simulations are illustrative teaching models with simplified physics, not engineering tools. Starship, Super Heavy and Falcon 9 are mentioned only to describe real-world examples; this project is not affiliated with SpaceX.
