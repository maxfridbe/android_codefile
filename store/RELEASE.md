# Store release handoff

Target: Google Play unless the owner selects another store. No store upload or publishing has been performed.

## Artifacts

Run `scripts/release-store.sh` using the existing private signing material. It creates a signed APK, signed Android App Bundle and R8 mapping file in output/codefile. Preserve the signing key and mappings privately. Play App Signing enrollment/upload-key configuration is an owner action; do not replace the installed-app signing key without planning the distribution consequences.

## Reproducible verification

The release script also verifies APK/AAB signatures against the existing public certificate fingerprint, package/version/SDK metadata, disabled debugging/backup, expected permissions and official bundle structure. It saves a verification report beside the artifacts. This gate deliberately rejects temporary CI signing keys.

Install official [bundletool 1.18.3](https://github.com/google/bundletool/releases/download/1.18.3/bundletool-all-1.18.3.jar) and set `BUNDLETOOL_JAR` to its path (default `/tmp/codefile-bundletool.jar`). The verifier pins SHA-256 `a099cfa1543f55593bc2ed16a70a7c67fe54b1747bb7301f37fdfd6d91028e29`. The builder container must be available; its bundled Java/keytool/jarsigner are used, so host JDK tools are not required. Run `python3 scripts/verify-release.py` to recheck existing artifacts without rebuilding.

## Code and packaging

- Package remains com.TechHurts.CodeFile; version names follow vYY.MMDD.### with monotonically increasing numeric version codes.
- Android API 36 target/compile; minimum API 24; AGP 8.10.1, Gradle 8.11.1, Java 17.
- Edge-to-edge system-bar, display-cutout and IME insets handled by native views.
- Release shrinking/obfuscation and resource shrinking enabled; no WebView runtime.
- INTERNET is the sole Android platform permission. AndroidX also declares an app-scoped signature permission for non-exported receivers. Local HTTP endpoints remain supported intentionally; public API endpoints require HTTPS.
- No native .so libraries: 16 KB ELF alignment does not apply. The store audit fails if native libraries are introduced so they must then receive an explicit alignment audit.
- App-private credentials use Android Keystore encryption; backup/device transfer disabled.
- In-app privacy policy under Support. Policy text and listing copy are included here.

## Owner and device gates before submission

- Supply developer/support email and a publicly hosted privacy-policy URL; ensure the policy's contact route matches the listing.
- Review Data safety answers in data-safety.md against the chosen API providers and actual deployment. Do not declare all traffic encrypted if users can configure local HTTP.
- Complete content rating, target audience, countries/pricing, developer verification, app access and any Play testing requirements applicable to the account.
- Capture genuine release screenshots on representative phone/tablet/fold devices. Native test renders in app/build are development evidence, not a substitute for installed-release screenshots.
- Run the signed release on API 24 and API 36, including gesture navigation, keyboard, rotation/fold posture, incoming shares, file Save, PDF serialization and API analysis. No physical device was attached during preparation.
- Run scripts/benchmark-startup.sh on a representative device, record before/after process-cold launch timings (CSV, device metadata and summaries are saved under output/benchmarks) and inspect startup timing fields in Support logs. Structural optimizations are implemented; no device speedup percentage is claimed.
- Upload the AAB to an internal test track, resolve Play pre-launch/device/policy feedback, then approve production publishing separately.

## Primary requirement references (checked September 13, 2026)

- Target API: https://support.google.com/googleplay/android-developer/answer/11926878
- 16 KB pages: https://developer.android.com/guide/practices/page-sizes
- API 36 behavior and edge-to-edge: https://developer.android.com/about/versions/16/behavior-changes-16
- User data/privacy: https://support.google.com/googleplay/android-developer/answer/10144311
- Data safety: https://support.google.com/googleplay/android-developer/answer/10787469
- AI policy scope: https://support.google.com/googleplay/android-developer/answer/14094294

CodeFile is a viewer/productivity tool with optional code analysis, not a general-purpose chatbot. Review the AI policy scope if that positioning or functionality changes; this is not a guarantee of Play approval.

## Dedicated CodeFile signing identity from v26.1205.003

CodeFile now uses its own dedicated RSA-4096 signing key, configured only in this repository's GitHub secrets. The public SHA-256 certificate fingerprint is in `signing-certificate.sha256`. CI checks it before uploading artifacts; trusted builds require both signing secrets and refuse temporary-key fallback. Pull-request builds without secrets remain available for validation only. Preserve the dedicated private key for future updates; generating another key would break ordinary in-place upgrades.

Earlier releases used other certificates, including the TTS certificate in v26.1205.002. Android will not allow an ordinary in-place upgrade from those APKs. Preserve app-local data/settings before uninstalling an older differently signed installation. Previous keys are retained privately, excluded from Git. TTS repository signing configuration is unchanged.
