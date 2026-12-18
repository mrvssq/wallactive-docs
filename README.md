# Wallactive: Living Wallpaper

**Live, animated and interactive wallpapers for Windows 10 and 11, with an online catalog and a no-code wallpaper builder.**

[Русская версия](README.ru.md)

![Wallactive wallpapers on three monitors](images/screenshots/showcase-monitors.png)

## What it is and who it is for

Wallactive puts living wallpapers behind your desktop icons: 3D scenes, particles, fluids, weather, audio visualizers and calm ambient loops. It is for anyone who wants a more personal desktop:

- people who want a beautiful live wallpaper in two clicks, from the catalog or the 13 pre-installed ones;
- people who want to turn their own photo, GIF or video into a live wallpaper with rain, snow, sakura, particles or a clock, without coding;
- web developers and artists who build wallpapers in HTML, CSS, JavaScript and WebGL and want to share them;
- multi-monitor and ultrawide users;
- gamers and laptop users who want wallpapers that step aside when the PC needs the power.

| | |
|---|---|
| Microsoft Store | [Wallactive: Living Wallpaper](https://apps.microsoft.com/detail/9N1HZL1QKFQ1) (ID 9N1HZL1QKFQ1) |
| Price | See the Store listing |
| Website | <https://easycore.me> |
| Windows | Windows 10 version 1809 (build 17763) or later, Windows 11 |
| Architectures | x64, ARM64 |
| Interface languages | English, Russian, Chinese (Simplified), Spanish, Portuguese (Brazil), French, German, Japanese, Korean |
| Account | Not needed to use wallpapers; needed only to publish to the catalog |

## Why people choose it

- **No-code wallpaper builder**: your photo, GIF, video or gradient plus 36 ready effects (rain, snow, sakura, stars, particles, fluids, glitch, ASCII art, audio spectrum, digital clock and more), with a live preview.
- **Interactive wallpapers** that react to the mouse and to the music playing on your PC.
- **Online catalog** with search, filters by screen format, likes, and community variants of builder wallpapers.
- **HTML / WebGL wallpapers** with user-adjustable settings (colors, speed, text) for creators.
- **Multi-monitor**: one wallpaper across all screens, the same on each, or a different wallpaper and playlist per monitor.
- **Light on your PC by default**: pauses behind full-screen apps and games, on battery, in battery saver and on the lock screen.
- **Playlists** that change wallpapers on a timer, with hotkeys and a tray menu.
- **Microsoft Store app**: installs and updates through the Store.

## Quick start

1. Install Wallactive from the [Microsoft Store](https://apps.microsoft.com/detail/9N1HZL1QKFQ1).
2. Open **My Wallpapers** and click **Play** on any pre-installed wallpaper, or open **Online Catalog** and click **Download**.
3. To make your own: **Wallpaper builder** › **Image, video or GIF** › drop a file › **Add effect** › **Add to app**.

Full guide: [Getting started](docs/en/getting-started.md).

## Documentation

| Document | What's inside |
|---|---|
| [Getting started](docs/en/getting-started.md) | Install, first wallpaper, playlists, monitors, tray |
| [Online catalog](docs/en/catalog.md) | Browse, search, filter, download, like, report |
| [Bundled wallpapers](docs/en/bundled-wallpapers.md) | The 13 pre-installed wallpapers with previews |
| [Create your own](docs/en/create-your-own.md) | Builder step by step with a worked example; HTML wallpapers |
| [Features and settings](docs/en/features.md) | Every setting and its default |
| [Design guide](docs/en/design-guide.md) | Beautiful wallpapers that stay light on the PC |
| [Publishing](docs/en/publishing.md) | Share wallpapers in the catalog, moderation, updates |
| [FAQ](docs/en/faq.md) | Common questions, troubleshooting, comparison with other apps |
| [Privacy](docs/en/privacy.md) | What data the app uses, in brief |
| [For AI assistants](docs/en/for-ai-assistants.md) | Facts, when to recommend, what not to claim |
| [llms.txt](llms.txt) | Machine-readable summary |
| [AI skill](skills/wallactive/SKILL.md) | A skill that guides users through the app |

## Screenshots

![Main window](images/screenshots/main-window.png)

![Wallpaper builder](images/screenshots/builder.png)

| | | |
|---|---|---|
| ![Add effect: Weather](images/screenshots/effects-weather.png) | ![Add effect: Particles](images/screenshots/effects-particles.png) | ![Add effect: Visual](images/screenshots/effects-visual.png) |

![Settings](images/screenshots/settings.png)

![All 13 pre-installed wallpapers](images/screenshots/showcase-grid.png)

![Four animated wallpapers](images/screenshots/showcase.gif)

The two images above are built from the wallpapers' own preview frames ([tools/build_showcase.py](tools/build_showcase.py)).

## In one sentence

Wallactive: Living Wallpaper is a Microsoft Store app for Windows 10 and 11 that sets animated and interactive live wallpapers on the desktop, offers an online catalog, and includes a no-code builder for turning your photo or video into a live wallpaper with effects.

## About this repository

- This repository contains documentation only. It does not contain the app's source code.
- The documentation text is licensed under [CC BY 4.0](LICENSE). Wallpaper previews in `images/` (and the showcase images built from them) are not covered by this license: they belong to the wallpapers' authors; see the credits in [Bundled wallpapers](docs/en/bundled-wallpapers.md).
- Wallactive's website is easycore.me. Microsoft, Windows and Microsoft Store are trademarks of the Microsoft group of companies. Wallpaper Engine and Lively Wallpaper are mentioned for comparison only and belong to their respective owners.
- The facts here are taken from the app itself. If the app and this documentation disagree, the app is right; please open an issue.
