# FAQ

## Contents

- [General](#general)
- [Performance and battery](#performance-and-battery)
- [Wallpapers and the builder](#wallpapers-and-the-builder)
- [Multiple monitors](#multiple-monitors)
- [Account, catalog and publishing](#account-catalog-and-publishing)
- [Troubleshooting](#troubleshooting)
- [How does Wallactive compare with Wallpaper Engine or Lively Wallpaper?](#how-does-wallactive-compare-with-wallpaper-engine-or-lively-wallpaper)

## General

**What is Wallactive?**
A Microsoft Store app for Windows 10 and 11 that shows animated and interactive wallpapers behind the desktop icons, with an online catalog and a no-code wallpaper builder.

**Where do I get it?**
Microsoft Store: <https://apps.microsoft.com/detail/9N1HZL1QKFQ1>.

**Do I need an account?**
No, not for browsing, downloading and using wallpapers. An account is needed only to publish your own wallpapers to the catalog.

**Which languages does it support?**
English, Russian, Chinese (Simplified), Spanish, Portuguese (Brazil), French, German, Japanese and Korean.

**Does it work offline?**
Yes. Installed wallpapers, including the 13 pre-installed ones, work without an internet connection. The online catalog, sign-in, publishing and live weather need internet.

**Does it start with Windows?**
By default, yes: **Launch when you sign in to Windows** is turned on at first run and starts the app minimized to the tray. Turn it off in **Settings**.

**How do I close it completely?**
Closing the window keeps it running in the tray. Right-click the tray icon and choose **Exit**.

## Performance and battery

**Will it slow down my games?**
By default (**Pause when an app is full screen**), the wallpaper on a monitor stops while a maximized or full-screen window covers it, including exclusive full-screen games. In **Span** mode it stops when every monitor is covered.

**What about laptops?**
**Pause on battery** and **Pause in battery saver** are on by default.

**What else saves resources?**
Wallpapers pause while the PC is locked and unload if Windows runs very low on memory. For wallpapers you make yourself, see the [design guide](design-guide.md).

## Wallpapers and the builder

**Can I use my own video or photo?**
Yes. Open **Wallpaper builder**, choose **Image, video or GIF** and drop your file. Add effects if you like. See [Create your own](create-your-own.md).

**Which file formats does the builder accept?**
Images: JPG, PNG, GIF, WEBP, BMP, SVG, AVIF. Video: MP4, WEBM, OGV, M4V, MOV. Sound: MP3, WAV, OGG.

**Do I need to know how to code?**
No for the builder. HTML wallpapers (folder or ZIP with HTML, CSS, JavaScript) are for people who code.

**Can wallpapers react to the mouse?**
Yes. Many builder effects and HTML wallpapers are interactive; filter **Show only › Interactive** in the catalog or in **My Wallpapers**.

**Can wallpapers react to music?**
Yes. The builder's **Dynamic** effects (**Audio Spectrum**, **Circle Spectrum**, **Sound Touch**) react to the sound playing on the PC.

**Can it show real weather?**
The pre-installed **Dynamic Weather** wallpaper can, after you set a location in **Settings › Weather**.

**Can I change colors or speed of a wallpaper?**
If the wallpaper has settings: select it in **My Wallpapers** and use **Wallpaper settings**. Builder wallpapers also support **Create your own variant**.

**Does it play wallpapers in random order?**
No. Playlists switch wallpapers in list order at the interval you set (1 minute to 30 days).

**Can I export a wallpaper to a file?**
Not in the Store version.

## Multiple monitors

**Can I have different wallpapers on each monitor?**
Yes. **Monitors › Mode › Separate per monitor**. Each monitor then has its own wallpaper and playlist.

**Can one wallpaper span all monitors?**
Yes, **Span across all monitors** is the default mode. **Clone to every monitor** shows the same wallpaper on each.

**Ultrawide screens?**
Filter the catalog by **Screen format** (21:9, 32:9) and set the builder's aspect ratio to match.

## Account, catalog and publishing

**How do I share my wallpaper?**
Sign in, then **Publish for everyone** on your wallpaper. It goes through moderation before it appears in the catalog. See [Publishing](publishing.md).

**Is there a size limit?**
Only for publishing; the app shows the limit if a wallpaper is too large. Wallpapers kept on your PC have no size limit.

**Is there a paid version?**
A Premium subscription is prepared in the app but currently switched off, and all features are available to everyone.

## Troubleshooting

**"Microsoft WebView2 is required"**
HTML wallpapers, the builder and live previews need the free Microsoft Edge WebView2 Runtime. Click **Install** in the message, then restart the app.

**The wallpaper has stopped moving.**
Check whether a window is maximized on that monitor, whether the laptop is on battery or in battery saver (see **Settings › Performance**), or whether Windows is low on memory.

**No sound from the wallpaper.**
Check **Settings › Sound › Wallpaper sound** and the tray **Mute** / **Unmute** item. With **Mute when other sound plays** on, wallpaper sound pauses while another app plays sound. **Output device** currently applies to video wallpapers only.

**Hotkeys don't work.**
They work only while the desktop is focused: click an empty spot on the desktop first.

## How does Wallactive compare with Wallpaper Engine or Lively Wallpaper?

All three are good ways to get live wallpapers on Windows, and each has its own focus. Wallpaper Engine is a paid app distributed through Steam with a large community workshop and a powerful editor. Lively Wallpaper is a free, open-source app with broad support for video, web pages and applications as wallpapers.

Wallactive's focus:

| | Wallactive |
|---|---|
| Distribution | Microsoft Store; updates come through the Store |
| Account | Not needed to use wallpapers; needed only to publish |
| Making wallpapers | Built-in no-code builder: your photo, GIF or video plus 36 ready effects (weather, particles, fluids, audio spectrum, clock and more) |
| Advanced wallpapers | HTML / CSS / JavaScript / WebGL wallpapers with user-adjustable settings |
| Sharing | Online catalog with moderation, likes and community "variants" of builder wallpapers |
| Resource use | Pauses per monitor behind full-screen windows, on battery and in battery saver by default |
| Languages | 9 interface languages |

Choose the one that fits your workflow. If you already use another wallpaper app, close it before using Wallactive so that two apps don't draw the desktop at the same time.
