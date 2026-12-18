# Design guide: beautiful wallpapers that stay light on your PC

A live wallpaper runs all day behind your work. A good one looks great at a glance and costs little. These are practical recommendations for builder and HTML wallpapers. Wallactive pauses wallpapers when you don't see them (see [Performance](features.md#performance)), but the cost while they are visible depends on the wallpaper itself.

## Contents

- [Composition](#composition)
- [Motion](#motion)
- [Color and readability](#color-and-readability)
- [Choosing the background](#choosing-the-background)
- [Effects and their cost](#effects-and-their-cost)
- [Sound](#sound)
- [Preview and catalog presentation](#preview-and-catalog-presentation)
- [HTML wallpapers: performance checklist](#html-wallpapers-performance-checklist)

## Composition

- **Keep the icon area calm.** Desktop icons sit on the left by default and the taskbar at the bottom. Put the subject and busy motion in the center or right.
- **Match the aspect ratio** to the target screen (16:9, 21:9, 32:9, 9:16). A wallpaper for an ultrawide monitor should be made in 21:9 or 32:9, not stretched.
- **One focal point.** Two or three effects that support one idea read better than ten competing ones.
- **Clock and text** (Digital Clock): place them where windows rarely cover them, for example the top corners, and keep opacity around 0.7-0.9.

## Motion

- **Slow is restful.** Wallpapers are seen out of the corner of the eye for hours. Lower **Speed** and **Intensity** usually look better than the defaults on large screens.
- **Loop seamlessly.** For video backgrounds, use clips whose first and last frames match.
- **Interactivity is a bonus, not a requirement.** Mouse effects only react when the desktop is visible and under the cursor. Make sure the wallpaper also looks good with no interaction.
- **Avoid flashing.** Strong flicker, fast strobing or lightning every few seconds is tiring and can be a problem for photosensitive people.

## Color and readability

- Dark and mid-tone backgrounds keep white icon labels readable. Very bright areas behind icons hurt readability.
- Pick effect colors from the background with **Pick from preview** (eyedropper) for a cohesive palette.
- Lower **Opacity** of overlay effects (snow, particles, holograms) so the background stays the star.

## Choosing the background

- **Image** is the lightest background. Use the screen's native resolution (for example 1920×1080 or 2560×1440); larger images add memory with no visible gain.
- **Video** costs decoding time all the time it plays. Prefer short loops, a resolution no bigger than the screen, and moderate bit rate. 30 fps is enough for most scenes.
- **GIF** files are large for their quality; a short MP4 or WEBM usually looks better and is smaller.
- **Color** (gradient) is free in terms of performance and works well with particle and light effects.

## Effects and their cost

Every effect draws every frame while visible. Rough guidance:

| Lighter | Heavier (GPU, WebGL simulations or many particles) |
|---|---|
| Rain, Snow, Stars, Lanterns, Bubbles, Pulse Grid, Particle Web, Digital Clock, Mouse Parallax | Paint Fluid, Particle Fluid, Stable Fluid, Spirit, Cloth, Point Cloud, ASCII Art, Glass Rain, Cinematic Snow, Sakura, Aero Bubbles, Heat Haze, Pixel Art, Glitch, Cobalt Ether, Matrix |

Knobs that change the cost:

- **Sim resolution** (Paint Fluid): 32-256. Lower is lighter.
- **Solver iterations** (Particle Fluid): 1-50. More is more accurate but heavier.
- **Particle density** / **Density** / **Petals** (Space up to 1000, Vortex up to 3000, Cinematic Snow up to 2000, Sakura up to 600). Start low and raise until it looks right.
- **Background blur** (Glass Rain, Heat Haze): stronger blur costs more.

Other tips:

- Hidden effects (eye button off) and removed effects are not included in the final wallpaper.
- Combining several heavy simulations on a 4K or multi-monitor setup multiplies the cost. Test on the weakest PC you care about.
- High-DPI screens render more pixels. A wallpaper that runs smoothly at 1080p may be heavier at 4K.

## Sound

- Most people work with wallpaper sound in the background. Keep music quiet (volume 20-40) and loop it seamlessly.
- Remember that Wallactive mutes wallpaper sound while other apps play sound by default (**Mute when other sound plays**).
- Audio-reactive effects (**Audio Spectrum**, **Circle Spectrum**, **Sound Touch**) react to whatever plays on the PC; they don't need a sound file in the wallpaper.

## Preview and catalog presentation

- Use **Generate manually** for interactive wallpapers and move the mouse while it records, so the preview shows the interaction.
- Write a name that says what the wallpaper shows ("Rainy night city", not "My wallpaper 3").
- Add up to 10 hashtags: subject, mood, colors, "interactive" if it reacts to the mouse.
- Set the correct **Aspect ratio** so users can filter by screen format.

## HTML wallpapers: performance checklist

- Draw with `requestAnimationFrame`, never with tight `setInterval` loops.
- Size canvases to the screen and consider rendering heavy WebGL passes at a lower internal resolution.
- Reuse objects instead of allocating every frame (avoids garbage-collection stutter).
- Keep the package small: compress images, use WEBM/MP4 instead of GIF, remove unused files. Publishing has a size limit (see [Publishing](publishing.md)).
- Add `data-ld-*` settings for density and speed so users can tune the cost on their PC ([how](create-your-own.md#make-settings-adjustable)).
