# Cloudbreaker

A dark T3 Code theme over a cloud-and-mountain photo. It comes in two versions in one theme, with optional restyled panels for usage, context and limits.

| Version | Shown in |
| --- | --- |
| Bright | Light mode, with a lighter sky and more of the photo showing |
| Evening | Dark mode, with a darker sky and the easiest reading |

**Bright**

![T3 Code with Cloudbreaker Bright: light clouds and mountains behind a chat, with usage gauges on the right](docs/bright.jpg)

**Evening**

![The same chat with Cloudbreaker Evening, where the sky is darker](docs/evening.jpg)

Menus, dialogs, settings and side panels are dark, see-through glass:

![The command palette in Cloudbreaker Bright, with the mountains blurred behind it](docs/glass.jpg)

## Optional panels

| Panel | What it restyles |
| --- | --- |
| Usage | CPU, memory and disk as ring gauges |
| Context | The context window bar, with tick marks |
| Limits | Session and weekly limits as bars with a pace marker, amber when close and red when over |

<img src="docs/panels.jpg" width="320" alt="Limits as bars, the context bar, and CPU, memory and disk as ring gauges">

## Install

**With an agent:** give it this repo and say "install Cloudbreaker". It asks which panels you want, then does the rest. This works on Windows, macOS and Linux.

> **Agents:** follow [AGENTS.md](AGENTS.md). Ask its question before you install anything.

**By hand:** copy the theme's `cloudbreaker.json` and `cloudbreaker.png` into `~/.t3/userdata/themes/`, then select Cloudbreaker in **Settings → Appearance**.

```sh
cp themes/all/cloudbreaker.json themes/cloudbreaker.png ~/.t3/userdata/themes/
```

`themes/all` has every panel and `themes/none` has none. The other folders are named after the panels they include, such as `themes/usage-context`.

T3 Code hides these panels by default. To show them, right-click the thread details card and tick **Machine load**, **Context window** or **Usage limits**.

There is also a smooth version of the background in `themes/smooth/cloudbreaker.json`, with its `.jpg` beside it. It has no panel options and lower text contrast.

Only one Cloudbreaker can be installed at a time. Smooth and the main theme use the same file names, so installing one replaces the other. When you switch, delete the leftover image from `~/.t3/userdata/themes/`: `cloudbreaker.jpg` after the main theme, or `cloudbreaker.png` after smooth.

If you installed an earlier version with `cloudbreaker-bright` or `cloudbreaker-evening`, delete `cloudbreaker-bright.json`, `cloudbreaker-bright.png`, `cloudbreaker-evening.json` and `cloudbreaker-evening.png` from that folder too.

## Readability

Text is tuned for a contrast of at least 4.5:1 against the brightest part of the photo behind it. Bright leaves the photo at full brightness behind the chat and uses lighter label colours instead. Evening adds a soft shade behind the chat. Panels, menus and dialogs are dark, blurred glass. The slide-over sidebar on phone-width windows is nearly solid, because it covers the chat. A few of T3 Code's own dimmed labels and project icons fall below that.

## Palette

| Role | Colour |
| --- | --- |
| Accent | `#4e707f` |
| Gradient start, focus ring | `#7896a3` |
| Gradient end | `#c3d3da` |
| Panels | `#0c0e0f` |
| Text | `#f5f5f5` |

## Editing

| File | Holds |
| --- | --- |
| `src/theme.json` | The name and colours shared by both versions |
| `src/bright.json`, `src/evening.json` | Each version's secondary text colours |
| `src/base.css` | Background, glass surfaces and readability fixes |
| `src/bright.css`, `src/evening.css` | The rules that differ between versions. The build applies Bright in light mode and Evening in dark mode |
| `src/mods/*.css` | The optional panels, one file each |

Run `python3 tools/build.py` after an edit to rebuild everything in `themes/`.

The CSS overrides T3 Code's own classes, so a T3 Code update that renames them can break parts of the theme.
