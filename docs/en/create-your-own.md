# Create your own wallpaper

There are two ways to make your own live wallpaper in Wallactive:

1. **Wallpaper builder**: your photo, GIF, video or a color gradient plus ready-made animated and interactive effects. No coding. Recommended for most people.
2. **HTML wallpaper**: your own web page (HTML, CSS, JavaScript, Canvas, WebGL, Three.js), added from a folder or ZIP archive.

## Contents

- [Part 1. The wallpaper builder](#part-1-the-wallpaper-builder)
  - [Open the builder](#open-the-builder)
  - [The builder screen](#the-builder-screen)
  - [Step 1. Background](#step-1-background)
  - [Step 2. Aspect ratio](#step-2-aspect-ratio)
  - [Step 3. Add effects](#step-3-add-effects)
  - [Step 4. Tune and arrange effects](#step-4-tune-and-arrange-effects)
  - [Step 5. Sound (optional)](#step-5-sound-optional)
  - [Step 6. Add to the app](#step-6-add-to-the-app)
  - [Editing later](#editing-later)
  - [Worked example: "Rainy night city"](#worked-example-rainy-night-city)
  - [Effect list](#effect-list)
- [Part 2. HTML wallpapers](#part-2-html-wallpapers)
  - [Add an HTML wallpaper](#add-an-html-wallpaper)
  - [Make settings adjustable](#make-settings-adjustable)
  - [React to system sound](#react-to-system-sound)
- [Limits](#limits)

---

## Part 1. The wallpaper builder

### Open the builder

Any of these:

- click **Wallpaper builder** in the navigation rail;
- click **Add**, then the **Wallpaper builder** card (**Recommended**, "Your photo or video + interactive effects");
- on the builder page, click **How do I make my own wallpaper?** for a guided tour.

### The builder screen

![Wallpaper builder](../../images/screenshots/builder.png)

- **Center**: a live preview of the real wallpaper. Every change shows up instantly.
- **Background** section: the base picture, video or color.
- **Effects** panel: the list of added effects with their settings. **Hide effects panel** / **Show effects panel** collapses it.
- **Aspect ratio** selector over the preview.
- Buttons: **Add to app** and **Clear fields** (resets effects, sound and background; cannot be undone).

There is no undo, so use the eye button to turn an effect off instead of removing it while you experiment.

### Step 1. Background

In **Background**, choose the type:

- **Image, video or GIF** (default). Drop a file onto **Drop a background here or click to choose**, or click it to pick one.
  - Images: JPG, JPEG, PNG, GIF, WEBP, BMP, SVG, AVIF.
  - Video: MP4, WEBM, OGV, M4V, MOV.
- **Color**: a two-color gradient with **Start color**, **End color** and **Angle**. Make both colors the same for a solid fill.

There is no file-size limit in the builder. Large videos still cost disk space and GPU time, see the [design guide](design-guide.md).

### Step 2. Aspect ratio

Choose 16:9 (default), 21:9, 32:9, 1:1 or 9:16 to match your screen. The preview changes shape accordingly. Ultrawide monitors usually want 21:9 or 32:9.

### Step 3. Add effects

![Add effect dialog, Weather category](../../images/screenshots/effects-weather.png)

1. Click **Add effect**.
2. Pick a category on the left: **Weather**, **Environment**, **Particles**, **Substance simulation**, **Visual**, **Dynamic**. Each card shows an animated preview and a description.
3. Click an effect. It is added on top of the existing layers and the dialog closes.

Each effect can be added once (it then shows **Added**), except **Digital Clock**, which you can add several times, for example to show different time zones.

Effect names are shown in English in every interface language.

### Step 4. Tune and arrange effects

Each effect gets a card in the **Effects** panel:

- sliders, color pickers (with **Pick from preview** eyedropper), dropdowns, checkboxes and image pickers for its settings;
- eye button: **Turn off effect (without removing)** / **Turn effect back on**;
- **Move up (in front of other effects)** / **Move down (behind other effects)**: effects higher in the list are drawn on top;
- **Reset to defaults**, **Remove effect**.

Effects marked as background filters (for example **Glass Rain**, **Pixel Art**, **Heat Haze**, **Mouse Parallax**) process the background itself, so they always stay below the other effects.

For **Digital Clock**, drag the clock in the preview to move it and pull a corner to resize it.

### Step 5. Sound (optional)

Under **Sound (optional)**, drop an MP3, WAV or OGG file. It plays on a loop for as long as the wallpaper is shown. Set its volume with **Sound**. If the background is a video with sound, **Video sound** has its own volume. **Remove sound** takes the file out.

Wallpaper sound also follows the app's **Settings › Sound** options (for example **Mute when other sound plays**).

### Step 6. Add to the app

1. Click **Add to app**. The **Add wallpaper** wizard opens at the **Details** step.
2. **Name** (required, up to 100 characters; suggested: **My wallpaper**), **Description (optional)** (up to 2000 characters), **Aspect ratio**, **Hashtags** (up to 10, no need to type #).
3. Click **Next** to the **Preview** step and choose:
   - **Generate automatically**: a 4-second animated preview;
   - **Generate manually**: a 4-second recording while you interact with the wallpaper (useful for mouse effects);
   - **Use your own file**: PNG, JPG, JPEG or GIF, up to 3 MB;
   - or no preview: the wallpaper gets a color placeholder.
4. Click **Add wallpaper**. It appears in **My Wallpapers**. Click **Play** to apply it.

Builder wallpapers run inside Wallactive only: their effects come from the app.

### Editing later

- **Open in builder** (context menu or details panel) re-opens your own builder wallpaper. The bar shows **Editing: …**; **Save changes** updates it in place.
- Once the wallpaper is published or has variants, its background and aspect ratio are locked; effects, sound and settings can still change.
- **Create your own variant** works on any builder wallpaper, including ones downloaded from the catalog.
- Every effect setting also appears in the wallpaper's **Wallpaper settings** panel in **My Wallpapers**, with an On/Off switch per effect, so you can tweak it without opening the builder.

### Worked example: "Rainy night city"

Goal: a night city photo with rain, a gentle 3D shift after the cursor, and a clock.

1. Open **Wallpaper builder**. If it holds a previous project, click **Clear fields**.
2. **Background** › **Image, video or GIF** › drop your night city photo (for example `city.jpg`).
3. **Aspect ratio** › 16:9 (or your monitor's ratio).
4. **Add effect** › **Weather** › **Rain**. In its card set:
   - **Intensity** 0.7 (default 0.5),
   - **Drop size** 1.2,
   - **Speed** 1.
5. **Add effect** › **Environment** › **Mouse Parallax**. Set **Strength** to 20 for a subtle depth effect. Because it is a background filter, it stays below the rain automatically.
6. **Add effect** › **Environment** › **Digital Clock**. Set **Format** to `14:05`, **Color** to white, **Opacity** 0.8, then drag the clock in the preview to the top-left corner.
7. Optional: **Sound (optional)** › drop `rain.mp3`, set **Sound** to 30.
8. Click **Add to app**. **Name**: `Rainy night city`. **Hashtags**: `rain`, `city`, `night`. **Next**.
9. Choose **Generate manually** and move the mouse over the preview while it records, so the parallax shows in the preview. Click **Add wallpaper**.
10. In **My Wallpapers**, click **Play** on the new card.

Result: the wallpaper is marked **Interactive** (it reacts to the mouse). You can later change rain intensity from **Wallpaper settings**, or make a "storm" version with **Create your own variant**.

### Effect list

36 effects in 6 categories. **I** = reacts to the mouse (makes the wallpaper "Interactive"). **BG** = background filter.

| Category | Effects |
|---|---|
| **Weather** | Rain; Cinematic Snow; Snow; Glass Rain (BG); Stars (I); Night Sky |
| **Environment** | Mouse Parallax (BG, I); Lanterns; Bubbles (I); Aero Bubbles (I); Sakura; Hologram (I); Digital Clock (can be added several times) |
| **Particles** | Space (I); Warp Speed (I); Matrix; Stamp (I, your PNG on each click); Vortex (I); Pulse Grid (I); Point Cloud (BG); Particle Web (I) |
| **Substance simulation** | Paint Fluid (I); Particle Fluid (I); Spirit (I); Stable Fluid (BG, I); Cloth (BG, I) |
| **Visual** | Glitch (BG, I); Glitch 2.0 (BG, I); ASCII Art (BG, I); Pixel Art (BG); Heat Haze (BG); Voronoi (I); Cobalt Ether |
| **Dynamic** (react to the sound playing on your PC) | Audio Spectrum; Circle Spectrum; Sound Touch |

The **Weather** category is visual effects only; it does not use real weather data. Real weather is shown by the bundled **Dynamic Weather** wallpaper.

---

## Part 2. HTML wallpapers

### Add an HTML wallpaper

1. Click **Add**. Choose the **HTML / CSS / JS** card.
2. **Choose HTML wallpaper**: click **Choose folder** or **Choose ZIP**, or drag a folder or ZIP archive onto the wizard (**Or drag a folder or ZIP archive here**). It must contain the wallpaper page (for example `index.html`) and its files. If there are several HTML files, pick **Choose the main file**.
3. **Details**: **Name**, **Description (optional)**, **Aspect ratio**, **Hashtags**.
4. **Preview**: as in the builder.
5. **Add wallpaper**.

HTML wallpapers can use mouse interactivity, Canvas, WebGL, Three.js and full interactive scenes.

### Make settings adjustable

To give users controls in **Wallpaper settings**, add attributes to any element in the page's HTML (this is the app's own built-in help, **I want to create my own wallpaper settings**):

- `data-ld-type`: `Color`, `Text`, `Range` or `Select` (spelled exactly like this).
- `data-ld-id`: a unique key of the parameter.
- `data-ld-name`: the name shown to the user.
- `data-ld-default`: the default value.
- `Range` also needs `data-ld-min` and `data-ld-max` (`data-ld-step` is optional, 1 by default).
- `Select` also needs `data-ld-options`: a JSON array of `{"name", "value"}` items.
- `data-ld-reload="true"` (optional): reload the page when the value changes.

The value is written to the element's `data-ld-value` attribute and the `--ld-value` CSS variable. `Color` also sets the element's text color, `Text` replaces its text. For `Range` and `Select`, read `data-ld-value` in your script and watch it with a `MutationObserver`. The attributes must be in the HTML file itself, not added by a script; they are read when the wallpaper is added or updated.

Example:

```html
<div id="accent" data-ld-type="Color" data-ld-id="accent" data-ld-name="Accent color" data-ld-default="#4488ff" hidden></div>
<div id="speed" data-ld-type="Range" data-ld-id="speed" data-ld-name="Speed"
     data-ld-default="1" data-ld-min="0.2" data-ld-max="3" data-ld-step="0.1" hidden></div>
<script>
  const speedEl = document.getElementById('speed');
  let speed = parseFloat(speedEl.dataset.ldValue || speedEl.dataset.ldDefault);
  new MutationObserver(() => { speed = parseFloat(speedEl.dataset.ldValue); })
    .observe(speedEl, { attributes: true, attributeFilter: ['data-ld-value'] });
</script>
```

### React to system sound

HTML wallpapers can visualize the sound playing on the PC. Call `window.wallpaperRegisterAudioListener(callback)`; the callback receives an array of 128 numbers: indexes 0-63 are the left channel and 64-127 the right, from low to high frequencies (logarithmic bands from 30 Hz to 16 kHz), roughly 0 to 1. This is the same function name and data format as Wallpaper Engine web wallpapers use. Sound capture starts only after a page subscribes, and only the spectrum reaches the page, never the audio itself.

```js
window.wallpaperRegisterAudioListener(bands => {
  const bass = (bands[0] + bands[1] + bands[64] + bands[65]) / 4;
  document.body.style.setProperty('--bass', bass.toFixed(3));
});
```

## Limits

- No size limit for wallpapers you keep on your PC.
- Preview image: up to 3 MB.
- Name: up to 100 characters; description: up to 2000; hashtags: up to 10, each up to 30 characters.
- Publishing has its own package size limit and file-type list, see [Publishing](publishing.md).
