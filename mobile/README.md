# AEXEYT for Android (APK)
The phone app is the same `www/` code wrapped in a Capacitor Android shell.
Nothing here touches the Windows build. Push to GitHub and the "Build AEXEYT APK" workflow:
1. copies `www/` into this folder and generates the Android project (Capacitor 6),
2. applies `overlay/` (launcher icons, keep-screen-on activity),
3. signs with `debug.keystore` (same key every build, so new APKs install over old ones and keep your library),
4. publishes `AEXEYT.apk` on the "AEXEYT for Android" release (tag `latest-android`).

Keep `debug.keystore` - if it changes, Android will refuse to update the app in place.
Inside the app, recordings are handed to Android's share sheet (Save to Files / Drive / ...), and the
"Pick a folder" stem option is hidden (Android WebViews have no folder picker - use "Pick files").
