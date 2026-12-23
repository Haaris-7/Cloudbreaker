# Installing Cloudbreaker

Follow these steps when someone asks you to install this theme. It takes one question and one file copy. Nothing needs to be built, and it works the same on Windows, macOS and Linux.

Bright and Evening are one theme. Bright shows in light mode and Evening in dark mode, so don't ask which version they want.

## 1. Ask one question

Ask it before you copy anything. Use your question tool if you have one, so the user can click instead of type. Use the wording below. Don't answer for them, and don't add more questions.

**Which panels should get the Cloudbreaker look?** (pick any)

| Option | Description |
| --- | --- |
| Usage | CPU, memory and disk as ring gauges. |
| Context | The context window bar, with tick marks. |
| Limits | Session and weekly limits as bars, with a pace marker. |
| None | Keep T3 Code's own panels. |

If they already answered it when they asked for the install, skip the question. If your question tool can't take several answers, ask in a normal message and let them reply in their own words, such as "usage and limits".

## 2. Find the themes folder

- If you have the `t3_theme_read` tool, use the `themesDir` it returns. This is always right, including for remote machines and custom setups.
- Otherwise use `.t3/userdata/themes` in the user's home folder. If `T3CODE_HOME` is set, use `userdata/themes` inside that folder.

Install on the machine that runs T3 Code's server. When you run inside T3 Code, that is the machine you are on.

## 3. Copy the files

If you don't have this repo yet, clone it to a temporary folder and delete that folder at the end.

Pick the folder that matches their answer:

| They picked | Folder |
| --- | --- |
| Usage, Context and Limits | `all` |
| Usage and Context | `usage-context` |
| Usage and Limits | `usage-limits` |
| Context and Limits | `context-limits` |
| Usage | `usage` |
| Context | `context` |
| Limits | `limits` |
| None | `none` |

The theme needs two files, side by side in the themes folder: its `cloudbreaker.json` from the folder above, and `cloudbreaker.png` from `themes/`. Keep the file names as they are.

Only one Cloudbreaker can be installed at a time, so the new files replace whatever Cloudbreaker was there before. Before copying, delete any of these that exist in the themes folder, and tell the user which ones you removed: `cloudbreaker-bright.json`, `cloudbreaker-bright.png`, `cloudbreaker-evening.json`, `cloudbreaker-evening.png` (from earlier versions), and `cloudbreaker.jpg` (the smooth background).

Run one of these from the root of this repo. Set the folder and the themes folder first.

macOS, Linux or WSL:

```sh
panels="all"
dest="$HOME/.t3/userdata/themes"
mkdir -p "$dest"
cp "themes/$panels/cloudbreaker.json" themes/cloudbreaker.png "$dest/"
```

Windows PowerShell:

```powershell
$panels = "all"
$dest = "$HOME\.t3\userdata\themes"
New-Item -ItemType Directory -Force $dest | Out-Null
Copy-Item "themes\$panels\cloudbreaker.json", "themes\cloudbreaker.png" $dest -Force
```

Leave every other file in that folder alone.

## 4. Turn it on

The theme id is `cloudbreaker`.

- With the `t3_theme_set` tool: call it with `themeId` set to `cloudbreaker`, and nothing else.
- Without it: ask the user to pick Cloudbreaker in **Settings → Appearance**.

If you have `t3_theme_read`, call it again. The theme should be `current` and listed with `hasBackground: true`. If that is false, the `.png` is missing or renamed.

## 5. Tell the user

Keep it short:

- That Cloudbreaker is on, and which panels were restyled.
- Bright shows in light mode and Evening in dark mode. If they want a different mode for it, they can change that in **Settings → Appearance**.
- If they picked any panels: T3 Code hides these by default. To show them, open a thread, right-click the thread details card, and tick **Machine load** (Usage), **Context window** (Context) or **Usage limits** (Limits).
- If they use the desktop app on another computer: pick the theme there too, in **Settings → Appearance**. The mobile app doesn't use themes.
- They can ask you to change panels at any time.

## Changing or updating later

Copy the files again from the folder they want. The names are the same, so the new files replace the old ones. If the change doesn't show, switch to another theme and back.

# Editing the theme

Edit the files in `src/`, then run `python3 tools/build.py`. Don't edit the files in `themes/` by hand, because the build overwrites them.
