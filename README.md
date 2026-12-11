# RustDesk 1.5.5 Android build

Build-only configuration. No QTRON application, firmware, calibration data, or credentials are included.

- Downloads the unmodified official RustDesk source at `c8fcee54fa301850cbe22190e0c2dc38ba4f67bf` and its pinned submodule.
- Uses upstream bridge and Android build jobs, limited to Android ARM64.
- Builds a test APK with the CI debug signing key. It is not signed by RustDesk's release key.
- The APK is uploaded as an Actions artifact, not published as a release.
- Application runtime source is not changed. Only the build-time Gradle signing/heap adjustments from upstream CI are used.
- A fresh test signing key does not update an existing official RustDesk installation.
