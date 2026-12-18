# Features and settings reference

Every label below is the exact text of the app's English interface. Defaults are the app's own defaults on a new install.

## Contents

- [Wallpaper types](#wallpaper-types)
- [My Wallpapers](#my-wallpapers)
- [Wallpaper settings and alignment](#wallpaper-settings-and-alignment)
- [Copies and variants](#copies-and-variants)
- [Playlists](#playlists)
- [Monitors](#monitors)
- [Performance](#performance)
- [Sound](#sound)
- [Weather location](#weather-location)
- [Hotkeys](#hotkeys)
- [Other settings](#other-settings)
- [Tray menu](#tray-menu)
- [Account](#account)
- [Premium](#premium)
- [System requirements](#system-requirements)

## Wallpaper types

| Type | What it is | How you get it |
|---|---|---|
| HTML (web) wallpaper | A web page (HTML, CSS, JavaScript, Canvas, WebGL, Three.js) shown behind the desktop icons. Can be animated, 3D, interactive and adjustable. | Online Catalog, bundled wallpapers, **Add › HTML / CSS / JS** (folder or ZIP) |
| Builder wallpaper | An HTML wallpaper made in the **Wallpaper builder** from your photo, GIF, video or a color gradient plus effects. | **Wallpaper builder** |
| Video wallpaper | A video file. | Older video wallpapers can be edited; new photo, GIF and video wallpapers are made in the builder. |

HTML and builder wallpapers need the Microsoft Edge WebView2 Runtime.

## My Wallpapers

**Filters**

- **Type**: **Local**, **Published by me**, **Downloaded from catalog**, **Duplicates**, **Variants**.
- **Screen format**: aspect ratios.
- **Show only**: **Interactive**, **Editable in the builder**, **With wallpaper settings**.

**Sort**: **Date added**, **Name**, **Size**.

**Card badges**: **Active**, **In playlist**, **Local**, **Published**, **Pending review**, **Update under review**, **Update rejected**, **Duplicate**, **Variant**.

**Context menu** (items appear only where they apply):

| Item | What it does |
|---|---|
| **Show details** | Opens the details panel. |
| **Play** | Applies the wallpaper now and adds it to the playlist. |
| **Show in Online Catalog** | Opens the wallpaper's catalog page (published wallpapers). |
| **Publish for everyone** / **Publish update** | Sends the wallpaper to the catalog (sign-in required). See [Publishing](publishing.md). |
| **Update** | Installs a newer catalog version. |
| **Edit** | Opens your own wallpaper in the wizard to change its details or preview. |
| **Open in builder** | Re-opens your own builder wallpaper in the builder. |
| **Create your own variant** | Makes your own version of a builder wallpaper. |
| **Save as** | Makes an independent local copy with the current settings (not for builder wallpapers). |
| **Add to playlist** / **Remove from playlist** | Rotation membership. |
| **Like** / **Remove like** | For catalog wallpapers. |
| **Delete** | Removes the wallpaper from this PC (asks for confirmation). |

## Wallpaper settings and alignment

- **Wallpaper settings** appear in the details panel for HTML wallpapers whose author made options adjustable: colors, text, sliders and choice lists. Values apply live; **Reset to defaults** restores them. A badge **Has wallpaper settings** marks such wallpapers.
- **Wallpaper alignment**: **Fill** (cover), **Center** (fit), **Stretch**. Saved per wallpaper. Applies to video wallpapers only.

## Copies and variants

- **Save as** makes a local copy (a **Duplicate**). Copies cannot be published.
- **Create your own variant** (builder wallpapers only) makes your own version: the background and aspect ratio stay from the original, and you choose the effects, their settings, music and preview. The original does not change. A variant can be published once the original is published and approved.

## Playlists

- **Draft** is the working list. **Save as...** turns it into a named playlist; **Add playlist** creates a new one; the playlist menu has **Duplicate** and delete.
- **Every (min)**: 1 to 43,200 minutes (30 days). Default 5. Disabled with fewer than 2 wallpapers.
- **Play** / **Stop**; the running playlist shows **Running**.
- Order: sequential. No shuffle.
- **Now on screen** strip shows the current wallpaper, **Next in …** countdown, and previous/next buttons.
- In **Separate per monitor** mode each monitor has its own rotation.

## Monitors

**Mode**:

| Mode | Behavior |
|---|---|
| **Span across all monitors** (default) | One wallpaper stretched over all monitors as one canvas. |
| **Clone to every monitor** | The same wallpaper on each monitor. |
| **Separate per monitor** | Each monitor has its own wallpaper and playlist. |

- In **Separate per monitor** mode, choose the **Active monitor** by clicking it in the layout or in the navigation rail (up to 4 monitor items). Applying and playlist actions then affect that monitor.
- Monitor names can be renamed and reset (**Reset to default name**).
- **Sound** card (2+ monitors, not in Span mode, wallpaper sound on): in Separate mode, turn sound on per monitor; in Clone mode, sound plays only from the main monitor.

## Performance

![Settings: Performance, Hotkeys, Storage, About](../../images/screenshots/settings.png)

Settings › **Performance** (all on by default):

| Setting | Effect |
|---|---|
| **Pause when an app is full screen** | A monitor's wallpaper stops while a maximized or full-screen window covers it, so games and apps get the full power of the PC. |
| **Pause on battery** | Wallpapers stop while a laptop is unplugged. |
| **Pause in battery saver** | Wallpapers stop while Windows battery saver is on. |

Always-on behavior (no setting):

- Each monitor is checked separately, about once a second. Minimized windows, windows on other virtual desktops, the taskbar and transparent game/recording overlays don't count as covering. Exclusive full-screen Direct3D games are detected too.
- In **Span** mode the wallpaper pauses only when every monitor is covered.
- Wallpapers pause while the PC is locked.
- If Windows has under about 1 GB of available memory (RAM plus page file), wallpapers are unloaded; they return when more than about 4 GB is free again.

## Sound

Settings › **Sound**:

| Setting | Default |
|---|---|
| **Wallpaper sound** | On |
| **Volume** | 50% |
| **Play audio only when desktop is visible** | Off |
| **Mute when other sound plays** | On: wallpaper sound turns off while another app plays sound (video, music, games) and comes back when it stops. |
| **Output device** | **System default**. Currently only works for video wallpapers. |

The tray menu has **Mute** / **Unmute**.

## Weather location

Settings › **Weather** › **Location for live weather**. Used only by the **Dynamic Weather** wallpaper.

- Default: **Not set**. The wallpaper then shows the weather chosen in its own settings, and no weather requests are made.
- **Detect automatically** uses Windows location (asks permission), or type a city in **Or enter a city** and click **Find** (offline search in a built-in place list).
- The location is rounded to about 10 km. Weather data comes from MET Norway. **Forget location** removes it.

## Hotkeys

Settings › **Hotkeys**: **Next wallpaper in playlist** and **Previous wallpaper in playlist**.

- Not set by default (**Not set**). Click the button and press a shortcut. It must include Ctrl, Alt, Shift or Win, or be an F-key.
- Hotkeys work only while the desktop is focused (click an empty spot on it first). Keys are not taken from other apps.
- In **Separate per monitor** mode the playlist of the monitor under the mouse cursor switches.

## Other settings

- **Language**: **System** or one of 9 languages.
- **Theme**: **System**, **Light**, **Dark**.
- **Launch when you sign in to Windows**: starts minimized to the tray. Turned on at first run.
- **Tour** › **Take the tour again**.
- **Storage** › **Catalog preview cache** › **Clear**.
- **About**: version, website, support email, **Privacy Policy**, **Terms of Service**, **Updates** › **Check for updates** (opens Microsoft Store when an update exists).

## Tray menu

**Show application**, **Mute** / **Unmute**, **Next wallpaper**, **Rate the app**, **Exit**. Double-click the icon to open the window. Closing the window with **X** keeps the app in the tray.

## Account

Not required for using, downloading or applying wallpapers. Required to publish wallpapers.

- Sign in with **Sign in with Microsoft** or **Sign in with email** (email + password, confirmed with a 6-digit code).
- **Profile**: avatar (**Upload your own** or pick a stock one), display name, **Change password**, **Sign out**.

## Premium

A Premium subscription exists in the app's code but is currently switched off by the server. While it is off, there is no Premium item in the app and every user has every feature, including wallpapers on 3 or more monitors.

## System requirements

| | |
|---|---|
| Windows | Windows 10 version 1809 (build 17763) or later; Windows 11 |
| Architectures | x64, ARM64 |
| Runtime | Microsoft Edge WebView2 Runtime (for HTML wallpapers, builder, previews) |
| Interface languages | English, Russian, Chinese (Simplified), Spanish, Portuguese (Brazil), French, German, Japanese, Korean |
| Permissions | Internet (catalog, sign-in, weather, updates); location (only for **Detect automatically** in Weather); launch at sign-in |
