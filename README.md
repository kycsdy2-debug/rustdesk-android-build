# RustDesk 1.5.5 Android build

## Enlarged DWIN controls

`android-large-ui.yml` applies `patches/android-large-controls.patch` to the pinned
source and doubles the Android management UI. Existing remote-view and camera
viewport coordinates are preserved. The change targets the 1920x1080 DWIN display.
Three widget tests cover physical control size and taps, scrolling and dialogs,
and the original session viewport and pointer coordinates.

The UI job reuses the native/bridge artifacts from successful run `48753202030`.
Those artifacts must still be available; after expiry, rebuild the baseline and
update the referenced run ID. `Tools/finalize_ui_apk.py` preserves the verified
native modules. Final APKs use the retained test key from the encrypted repository
secret `RUSTDESK_TEST_KEYSTORE`; never commit signing keys. The first baseline APK
used a different temporary test key and cannot be updated in place with this key.

## Original baseline

Build-only configuration. No QTRON application, firmware, calibration data, or credentials are included.

- Downloads the unmodified official RustDesk source at `c8fcee54fa301850cbe22190e0c2dc38ba4f67bf` and its pinned submodule.
- Uses upstream bridge and Android build jobs, limited to Android ARM64.
- Builds a test APK with the CI debug signing key. It is not signed by RustDesk's release key.
- The APK is uploaded as an Actions artifact, not published as a release.
- The original baseline does not change application runtime source. The enlarged UI job applies only the Dart UI patch described above.
- A fresh test signing key does not update an existing official RustDesk installation.
