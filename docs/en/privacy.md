# Privacy in brief

This page summarizes what the app does with data, based on the app's behavior. The binding document is the official **Privacy Policy**: <https://easycore.me/privacy_policy.html>. Terms of Service: <https://easycore.me/terms_of_service.html>.

## Contents

- [What stays on your PC](#what-stays-on-your-pc)
- [What is sent to the Wallactive server](#what-is-sent-to-the-wallactive-server)
- [Location and weather](#location-and-weather)
- [Microphone, camera and system sound](#microphone-camera-and-system-sound)
- [Account](#account)
- [Contacts](#contacts)

## What stays on your PC

- Installed wallpapers, settings, playlists and the catalog preview cache are stored locally in your user profile.
- Sign-in data is stored encrypted with Windows data protection.
- Using wallpapers does not need an account.

## What is sent to the Wallactive server

The app talks to its own server (`ld.easycore.me`) to show the catalog, count downloads and likes, sign in and publish. With these requests it sends:

- an app-specific device identifier provided by Windows (used, for example, to count likes without an account);
- the system language and time zone;
- the Windows user account name;
- the sign-in token, when you are signed in.

**Crash reports.** When the app crashes, it sends a report to the same server: the error, the app version and the last lines of the app's own session log (system events such as sleep and memory state). Memory dumps are analyzed on the PC and are not uploaded. There is no setting to turn crash reports off.

## Location and weather

- Location is used only if you set it in **Settings › Weather** (off by default), and only for the **Dynamic Weather** wallpaper.
- **Detect automatically** asks Windows for permission; city search works offline.
- The location is rounded to about 10 km before it is saved, and only this rounded location is sent to the weather provider MET Norway (`api.met.no`).
- **Forget location** deletes it.

## Microphone, camera and system sound

- Wallpaper pages cannot use the microphone, camera or geolocation.
- Audio-reactive wallpapers receive only a frequency spectrum of the sound playing on the PC, computed locally. No audio is recorded or sent anywhere.

## Account

- Sign in with Microsoft or with email and password (email confirmed by a 6-digit code). Signing in requires agreeing to the Privacy Policy and Terms of Service.
- Your display name and avatar are public on wallpapers you publish.

## Contacts

- Website: <https://easycore.me>
- Support: support@easycore.me
