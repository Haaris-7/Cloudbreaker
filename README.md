# Cloudbreaker

A dark T3 Code theme over a cloud-and-mountain photo. It comes in two versions, with optional restyled panels for usage, context and limits.

| Version | Pick it for |
| --- | --- |
| Cloudbreaker Bright | A lighter sky, with more of the photo showing |
| Cloudbreaker Evening | A darker sky and the easiest reading |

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

**With an agent:** give it this repo and say "install Cloudbreaker". It asks which version and which panels you want, then does the rest. This works on Windows, macOS and Linux.

> **Agents:** follow [AGENTS.md](AGENTS.md). Ask its two questions before you install anything.

**By hand:** copy a version's `.json` and `.png` into `~/.t3/userdata/themes/`, then select it in **Settings → Appearance**.

```sh
cp themes/all/cloudbreaker-evening.json themes/cloudbreaker-evening.png ~/.t3/userdata/themes/
```

`themes/all` has every panel and `themes/none` has none. The other folders are named after the panels they include, such as `themes/usage-context`.

T3 Code hides these panels by default. To show them, right-click the thread details card and tick **Machine load**, **Context window** or **Usage limits**.

There is also a smooth version of the background in `themes/cloudbreaker.json`, with its `.jpg` beside it. It has no panel options and lower text contrast.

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
| `src/theme.json` | Colours shared by both versions |
| `src/bright.json`, `src/evening.json` | Each version's name and secondary text colours |
| `src/base.css` | Background, glass surfaces and readability fixes |
| `src/bright.css`, `src/evening.css` | The shading and text colours that differ between versions |
| `src/mods/*.css` | The optional panels, one file each |

Run `python3 tools/build.py` after an edit to rebuild everything in `themes/`.

The CSS overrides T3 Code's own classes, so a T3 Code update that renames them can break parts of the theme.
