# Code signing policy

**Status: ClipForge releases are not code signed yet.** The project is preparing an application to
[SignPath Foundation](https://signpath.org), which signs open-source projects for free. This page describes how signing
will work, and it will be updated if the application is accepted. Until then Windows warns about the download; check it
with the SHA-256 and the build attestation on the release page.

## What gets signed

- Only files built from this repository, by its own build scripts. Today that is `ClipForge.exe`, built from
  `dev/portable/clipforge_exe.py`.
- Third-party programs and libraries in the package (Python, FFmpeg, the Python packages) are not signed in
  ClipForge's name. Their licenses are in
  [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md).

## How a release is built

- GitHub Actions builds every release from its version tag
  ([release.yml](../.github/workflows/release.yml)) and attaches a build provenance attestation.
- Every signing request is approved by hand. Nothing is signed automatically.

## Team and roles

| Role | Who | What it means |
|---|---|---|
| Author | [DrummingBird1](https://github.com/DrummingBird1) | Can change the source code |
| Reviewer | [DrummingBird1](https://github.com/DrummingBird1) | Reviews every change from anyone else before it is merged |
| Approver | [DrummingBird1](https://github.com/DrummingBird1) | Approves each signing request |

Multi-factor authentication is required for everyone with a role, both on GitHub and on the signing service.

## Privacy

ClipForge has no analytics and no telemetry, and your videos and settings stay on your PC. It connects to other systems
in these cases:

**By itself**

- When it opens, it asks the GitHub API whether a newer version exists
  ([GitHub privacy statement](https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement)).
- When you use captions, it asks Hugging Face for the speech-to-text model: it downloads it the first time and checks it
  for changes later ([privacy policy](https://huggingface.co/privacy)).

**When you ask for it in the data videos editor**

- Downloading public data (World Bank, OECD, Israel's Central Bureau of Statistics), flag images (flagcdn.com), map
  files (GitHub), or a link or Google Sheet that you paste.

**Only after you set the feature up with your own account or key**

| Feature | What is sent | Their terms |
|---|---|---|
| AI titles, descriptions, tags and narration drafts (Gemini) | Frames from your clips and text, to Google | [Gemini API terms](https://ai.google.dev/gemini-api/terms), [Google privacy policy](https://policies.google.com/privacy) |
| YouTube upload and channel stats | The videos you publish and their details | [YouTube terms](https://www.youtube.com/t/terms), [Google privacy policy](https://policies.google.com/privacy) |
| Discord bot and Discord notifications | Messages and the clips you send | [Discord privacy policy](https://discord.com/privacy) |
| Twitch clip import | Requests for your channel's clips | [Twitch privacy notice](https://www.twitch.tv/p/legal/privacy-notice/) |
| Steam monitor (part of the Discord bot) | The game and Steam IDs you configure | [Steam privacy policy](https://store.steampowered.com/privacy_agreement/) |
| RSS monitor (part of the Discord bot) | Requests to the feeds you add | Each feed's own site |
| TikTok publishing (needs the separate `tiktok-uploader` tool, not included) | The video you publish | TikTok's terms and privacy policy |

OBS control and the optional local AI model (Ollama) talk to programs on your own computer.

## Reporting a problem

If a signed file behaves in a way this page does not describe, report it privately through the
[security page](https://github.com/solvaris-studio/clipforge-app/security/advisories/new).
