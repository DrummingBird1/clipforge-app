<div align="center" markdown="1">

![ClipForge logo](docs/images/logo.svg)

# ClipForge

**A video studio for gameplay clips and data videos, running on your own Windows PC.**<br>
Edit, brand and export Shorts, TikToks and YouTube videos from your browser, with nothing uploaded anywhere unless you ask for it.

[Download](https://github.com/solvaris-studio/clipforge-app/releases/latest) · [Install with Scoop](#or-with-scoop) · [Your first video](docs/getting_started.md) · [Docs site](https://solvaris-studio.github.io/clipforge-app/) · [Roadmap](ROADMAP.md) · [עברית](README.he.md)

[![Latest release](https://img.shields.io/github/v/release/solvaris-studio/clipforge-app)](https://github.com/solvaris-studio/clipforge-app/releases/latest)
[![Downloads](https://img.shields.io/github/downloads/solvaris-studio/clipforge-app/total)](https://github.com/solvaris-studio/clipforge-app/releases)
[![CI](https://github.com/solvaris-studio/clipforge-app/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/solvaris-studio/clipforge-app/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue)](LICENSE)
![Platform: Windows](https://img.shields.io/badge/platform-Windows-0078D6)
![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-3776AB)

![A clip loads into the studio, a style is picked, Run, and the Short is in outputs](docs/images/demo.gif)

</div>

## Why ClipForge

- 🔒 **Local first.** Your clips never leave your PC. The studio, the data videos and the outputs screen need no account and no key.
- 🎯 **One run, every target.** Shorts, TikTok, Instagram and YouTube versions come out of a single run, each in its own format.
- ⚡ **Fast with a graphics card, fine without.** Exports use the card's encoder (NVIDIA, AMD or Intel) when there is one, and the CPU when there isn't.
- 🧰 **Nothing to install.** Unzip it, double-click `ClipForge.vbs`, and it opens in your browser. Delete the folder to remove it.
- 🆓 **Free and open source.** MIT license.
- 🤝 **Built with AI help.** ClipForge was built with the help of AI and reviewed by the developer.

## What it does

| | |
|---|---|
| 🎞️ **Studio**<br>A video editor in the browser. **Simple** mode takes you from a folder to finished videos in four steps, and **Normal** and **Expert** open every setting. | 📊 **Data videos**<br>Turn a table into an animated chart video (bar races, lines, maps) with titles, narration and captions. |
| 📂 **Outputs**<br>Every video you made, in one place, with a player and quick actions. | 📱 **Phone screen**<br>See what's running, approve clips and run things again from your phone. |
| 🔔 **Notification center**<br>Finished runs, failures and anything that needs you. | 🤖 **Optional automation**<br>Clip detection, AI titles and descriptions, YouTube upload, a Discord bot, Twitch clip import and an OBS replay watcher. Each one is off until you set it up (see [Optional features](#optional-features)). |
| 🔴 **Recording**<br>Record the screen, a PC game, or a console through a capture card. Keep a replay buffer and save the last moments as a clip, or control OBS from the same screen. | 📥 **Import**<br>Bring in clips from NVIDIA, AMD, Xbox Game Bar, Steam, OBS and Elgato, and from a PlayStation, Xbox or Switch. |

In the studio you can:

- Trim, crop to vertical, and add layers: text, images, a logo or watermark, a frame, the file name.
- Add captions and normalize the loudness.
- Export to several targets (Shorts, TikTok, Instagram, YouTube, Twitch, Kick, Discord) in one run, with a live player that shows the result as you edit.
- Mix the microphone over the game from a recording with separate tracks, and cut a long recording into several Shorts.
- Keep a project per folder, and save your look as a style or a template.

## A look inside

![The studio: the clip queue, the live player and the timeline](docs/images/studio.png)

| | |
|---|---|
| ![Simple mode: a folder, targets, a look and Run](docs/images/simple.png) | ![A frame with rounded corners, the file name and wrapped captions in the live player](docs/images/branding.png) |
| Simple mode: a folder, where the videos go, a look, and Run | Branding, live in the player: a frame with rounded corners, the file name and captions that wrap |
| ![The data videos editor](docs/images/dataviz.png) | ![Outputs](docs/images/outputs.png) |
| Data videos editor | Outputs |
| ![The phone screen](docs/images/phone.png) | ![The notification center](docs/images/notifications.png) |
| Phone screen | Notification center |

### Recording and publishing

![The Recording screen: the replay buffer, full recording, the source, microphone and camera, and import](docs/images/recording.png)

| | |
|---|---|
| ![A console through a capture card, with the PlayStation 5 profile](docs/images/recording_console.png) | ![A selected output with Publish on YouTube and TikTok, Send to Discord and Upload package](docs/images/packages.png) |
| A console through a capture card: PlayStation, Xbox or Switch, each with its own profile. The card is measured first, so the recording uses what it really delivers | Publishing from Outputs: YouTube, TikTok, Send to Discord, and an upload package for Reels, Twitch and Kick |
| ![Long recording to several Shorts: count, length, microphone, zoom, slow motion and face tracking](docs/images/shorts.png) | ![The video encoder in Global settings: what was found on this computer and what is in use](docs/images/encoders.png) |
| A long recording becomes several Shorts, with a zoom and slow motion on the peak and a facecam that follows your face | The encoder follows your graphics card: NVIDIA, AMD or Intel |

## Install

1. Download the ClipForge zip from the [latest release](../../releases/latest).
2. Extract it to a folder of your choice, for example `C:\ClipForge`.
3. Double-click `ClipForge.vbs`. ClipForge opens in your browser.

There's no installer and no admin rights are needed. Everything stays in that folder, so removing ClipForge means deleting the folder.

### Or with Scoop

If you use [Scoop](https://scoop.sh):

```powershell
scoop bucket add clipforge https://github.com/solvaris-studio/scoop-clipforge
scoop install clipforge
```

Then start ClipForge from the Start menu. `scoop update clipforge` installs a new version, and your settings and videos (`data` and `workspace`) are kept between updates.

### Requirements

- Windows 10 or 11, 64-bit.
- A graphics card is optional. With an NVIDIA, AMD or Intel card, exports use its encoder and finish much faster. Without one, ClipForge encodes on the CPU.
- Disk space for the app (about 1 GB) and for your videos.

## Your first video

1. Click **Studio** in the left sidebar, then **Choose folder**, and pick a folder with a few clips.
2. Under **Where are the videos going?**, tap Shorts, TikTok or YouTube, and pick a **Look**.
3. Press **Run**. Your videos appear in **Outputs**.

The full walkthrough, with screenshots, is in [Your first video in 5 minutes](docs/getting_started.md).

## Optional features

The studio, the data videos editor and the outputs screen work with no account and no key. The features below each need an account or a key of your own. Without them ClipForge works the same, just without that feature.

| Feature | What you need | How to set it |
|---|---|---|
| Discord bot: approve clips and run tasks from Discord | A Discord bot token | `DISCORD_TOKEN` |
| AI titles, descriptions and clip detection (Gemini) | A Gemini API key | `GEMINI_API_KEY` |
| YouTube upload and channel stats | An OAuth client of type "Desktop app" for the YouTube Data API v3, from Google Cloud | Save it as `client_secret.json` in the ClipForge folder. The first upload asks you to sign in. |
| Twitch clip import | A Twitch app (client ID and secret) and your channel name | `TWITCH_CLIENT_ID`, `TWITCH_CLIENT_SECRET`, `TWITCH_CHANNEL_NAME` |
| OBS: control from the Recording screen, and the replay watcher | OBS with its WebSocket server turned on (Tools, WebSocket Server Settings) | `OBS_WEBSOCKET_PORT` (default 4455) and `OBS_WEBSOCKET_PASSWORD`, if you set one |
| Send to Discord from the Outputs screen | The Discord bot running, and `/clip_channel` in the channel you want | `DISCORD_TOKEN` |

Keys go in a text file named `.env` in the ClipForge folder, one per line, for example `GEMINI_API_KEY=your-key`. Add only the ones you use. The 🩺 diagnostics screen shows which keys are set and can check that they still work.

## Privacy

ClipForge needs no account and has no analytics or telemetry of its own.

**Kept on your PC**

- Videos, outputs, projects and settings: `workspace/` and `data/` in the ClipForge folder (a winget install keeps them in `%LOCALAPPDATA%\ClipForge`), or an export folder you pick.
- Keys and sign-ins for optional features: files in the ClipForge folder (`.env`, `client_secret.json`, `youtube_token.json`, `tiktok_cookies.txt`) or Windows Credential Manager. The speech-to-text model sits in the Hugging Face cache in your user folder.

**Sent over the internet**

| When | To | What |
|---|---|---|
| Every time ClipForge opens | GitHub | A request for the latest version number |
| Captions | Hugging Face | A request for the speech-to-text model: downloaded the first time, checked for changes later. Your audio and video are not sent |
| AI titles, clip judging and narration drafts, with your Gemini key | Google | Still frames from your clips, and text |
| YouTube, TikTok or Discord, once you set them up | That service | The videos you publish or send, their details and messages; channel stats are read from YouTube |
| Twitch import, Steam and RSS monitors, once you set them up | Twitch, Steam, the feeds you add | Your keys, channel name or Steam and game IDs, to fetch clips and news |
| Data videos, when you ask | World Bank, OECD, Israel's CBS, flagcdn.com, GitHub, or a link you paste | A request to download data, flags or maps |

Each service sees your IP address and handles what it gets under its own terms; they are linked in the
[code signing policy](docs/code_signing_policy.md#privacy).

**Your video files**

- Editing and rendering happen on your PC. A video leaves it only when you publish or send it, or through an automatic publishing or sharing run that you set up.
- Edits are saved as new files. Some tools do move originals: the story cutter moves a recording it has processed to `workspace/Processed_Gameplay`, and the approval, renaming and cleanup tools move or rename files when you use or turn them on (duplicates go to the Recycle Bin).
- The browser screen is served on `127.0.0.1` with an access token that changes at every start. Opening it from your phone (local network or Tailscale) is off until you turn it on.

## Troubleshooting

<details markdown="1">
<summary><b>"Windows protected your PC" when I open <code>ClipForge.vbs</code>.</b></summary>

ClipForge isn't signed with a code-signing certificate, so Windows SmartScreen warns about it like any unsigned file from the internet. Click **More info**, then **Run anyway**. To avoid the warning for the extracted files, right-click the zip *before* extracting it, choose **Properties**, tick **Unblock** and click **OK**. To check that the zip is the one that was published, compare its SHA-256 with the release notes or with `SHA256SUMS.txt` on the release page. In PowerShell: `Get-FileHash .\ClipForge-<version>-win64.zip`.

</details>

<details markdown="1">
<summary><b>My antivirus blocks or quarantines a file.</b></summary>

`ClipForge.vbs` is a small script that starts the bundled Python (`launcher.pyw`) without a console window, and some antivirus programs flag launchers like that by heuristics. Check the zip's SHA-256 as above, restore the file, and add the ClipForge folder as an exception. Release zips are built from this repository's source with `dev/build_portable.py`; check the SHA-256 against the release notes. Once CI runs on the public repository, releases are built by GitHub Actions and carry a build attestation (`gh attestation verify`).

</details>

<details markdown="1">
<summary><b>I don't have an NVIDIA graphics card.</b></summary>

You don't need one. HEVC and AV1 also encode on AMD (AMF) and Intel (Quick Sync) cards, and on the CPU when there is no suitable card; **General settings** shows which encoder was found and which is in use. The NVENC presets of the Shorts publisher switch to the card you have. The studio's H.264 output and the Shorts publisher's default preset (CPU Fallback, H.264) always use the CPU.

</details>

<details markdown="1">
<summary><b>Port 8878 is in use.</b></summary>

ClipForge listens on `127.0.0.1:8878`. When something already answers on that port, `ClipForge.vbs` assumes ClipForge is running and only opens the browser, so if another program uses the port you get its page or an error instead of ClipForge. Find it with `netstat -ano | findstr :8878` (the last column is the process ID; Task Manager shows it on the Details tab), close it, and start ClipForge again.

</details>

<details markdown="1">
<summary><b>Where is my data?</b></summary>

In the ClipForge folder, next to `ClipForge.vbs`: settings, the database and logs in `data/`, and your videos, outputs and projects in `workspace/` (or in the export folder you chose in the settings). Keys are in `.env` in the same folder, and the YouTube sign-in in `client_secret.json` and `youtube_token.json`.

</details>

<details markdown="1">
<summary><b>How do I update to a new version?</b></summary>

ClipForge tells you when a new version is out and links to the release page. Stop ClipForge (right-click its tray icon and choose **Stop server**), extract the new zip to a new folder, and copy `data/`, `workspace/`, `.env` and your YouTube files (`client_secret.json`, `youtube_token.json`) from the old folder into it. Start the new `ClipForge.vbs`, and delete the old folder once everything works.

To skip the copying next time, keep your data outside the app folder: move `data/` and `workspace/` to folders of your choice and set the user environment variables `CLIPFORGE_DATA_DIR` and `CLIPFORGE_WORKSPACE_DIR` to them (Windows settings: "Edit environment variables for your account"). After that, a new version only needs to be extracted.

</details>

<details markdown="1">
<summary><b>How do I uninstall?</b></summary>

Stop ClipForge (tray icon, **Stop server**) and delete its folder. ClipForge doesn't install anything else, with two exceptions:
- If you turned on the wake timer, turn it off in the settings first, or delete the `ClipForge\WakeForNextTask` task in Task Scheduler.
- If you set a Discord webhook for data-video notifications, it's saved in Windows Credential Manager (Windows Credentials, an entry ending in `@RocketLauncher`).

</details>

## Code signing policy

Releases are not code signed yet. How signing will work, who approves it and what the app sends
over the network: [Code signing policy](docs/code_signing_policy.md).

## License

ClipForge is released under the MIT license; see [LICENSE](LICENSE). Third-party parts, including the ffmpeg that comes with the release, keep their own licenses, listed in the notices that ship with it.

## For developers

Running from source, tests and the code layout: [docs/development.md](docs/development.md). What's planned next: [ROADMAP.md](ROADMAP.md).

[by Solvaris](https://solvaris-website.pages.dev/projects/clipforge/) · [More games, extensions and tools](https://solvaris-website.pages.dev/)
