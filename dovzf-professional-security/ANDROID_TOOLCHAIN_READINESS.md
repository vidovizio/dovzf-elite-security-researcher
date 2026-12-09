# Android Toolchain Readiness

Status on 2026-12-10: **NOT INSTALLED — NOT FUNCTIONAL.**
Verified missing in this workspace (capability audit, 2026-12-10):
apktool, jadx, adb, Frida, objection; also no Java runtime, which
several of these require. No Android testing capability is claimed
until every item in the verification checklist below passes.
**Nothing in this document has been installed. Installation requires
the user's explicit approval, per tool, in a live turn.**
The user's work phone (Oppo F11, ShopeeFood driver phone) is **never**
a test device. Dynamic testing targets an emulator or a dedicated
test device only.

## Tool requirements

### Java runtime (prerequisite)
- Requirement: JRE/JDK 11+ (jadx and apktool run on the JVM).
- Current state: `java` not found (verified).
- Safe source: the distribution's package manager or Adoptium —
  never a random binary mirror.

### apktool
- Purpose: decode APK resources/AndroidManifest, rebuild test APKs.
- Requires: Java. Approx. footprint: small (single jar + wrapper).
- Safe install: official apktool site / GitHub release (ibotpeaches),
  checksum verified against the release page before use.

### jadx
- Purpose: DEX → Java decompilation for static review.
- Requires: Java 11+. 
- Safe install: official GitHub release (skylot/jadx), checksum verified.

### adb (Android platform-tools)
- Purpose: device/emulator communication, logcat, file pull for
  **researcher-owned** test apps/devices.
- Safe install: Google's official platform-tools package only.

### Frida (+ objection, optional layer)
- Purpose: dynamic instrumentation of a test app on a rooted emulator
  or dedicated test device.
- Requires: frida-server matching the client version on the **test
  device/emulator only**; objection is a Frida-based convenience layer.
- Hard rule: never on the user's work phone, never against third-party
  apps outside a program's scope.

### Emulator
- Options: Android Studio AVD (heavy — this VM's RAM makes it
  impractical; prefer the Prized grapefruit box or the user's VPS only
  with explicit approval and a resource plan), or a cloud emulator
  under a program-appropriate account.
- Requirement: a rooted, snapshot-able AVD dedicated to testing.

## Static analysis workflow (once installed)
1. Program gate + scope confirm the APK/app is in scope.
2. Obtain the APK from an official channel (program-provided or the
   researcher's own test device — not a mod/repack site).
3. jadx decompile → review with the `security_audit` method and the
   upstream DESKTOP-MOBILE-AND-LOCAL-IPC.md classes: exported
   components, intent handling, WebView bridges, storage of secrets,
   certificate pinning, IPC.
4. apktool decode → manifest and network-security-config review.
5. Findings follow the standard verdict + reporting pipeline.

## Dynamic analysis workflow (once installed)
1. Emulator/dedicated device only; test accounts only.
2. adb + logcat observation; Frida hooks on the **test app** for
   runtime verification of static candidates (e.g. pinning behaviour,
   root checks, local storage encryption).
3. No traffic interception of other apps; no persistence; full cleanup.

## Safe installation procedure (when the user approves)
1. User approves the specific tool list in a live turn.
2. Download only from the official sources above; verify checksums /
   signatures before running anything.
3. Install into a dedicated directory under `~/workspace/tools/`
   (the pattern used for Foundry/Nuclei), never system-wide with sudo.
4. Record version + source + checksum in
   `~/workspace/bounty-toolkit/INVENTORY.md`.
5. Run the verification checklist below; only then update capability docs.

## Tool verification checklist
- [ ] `java -version` prints 11+
- [ ] `apktool --version` prints a version; decode of a **self-built
      hello-world APK** succeeds
- [ ] `jadx --version` prints a version; decompile of the same test APK succeeds
- [ ] `adb version` prints; `adb devices` lists the **emulator/test device only**
- [ ] `frida --version` prints; `frida-ps -U` works against the emulator
- [ ] Emulator snapshots and resets cleanly
- [ ] INVENTORY.md updated with versions, sources, checksums
- [ ] Capability audit files updated to move Android from
      "Not available" to its true new status — and not before
