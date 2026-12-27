<div align="center">

<img src="docs/banner-3d.gif" alt="Animated 3D VoiceForge banner showing a metallic microphone, moving waveform and genuine project logo" width="100%">

# VoiceForge: Local AI Text-to-Speech Studio (Pocket TTS)

**Local-first speech synthesis powered by Pocket TTS. Generate speech from text, manage voices, create authorized
voice clones, mix background music and process many lines at once, all from a browser interface.**

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white)](requirements.txt)
[![FastAPI](https://img.shields.io/badge/FastAPI-backend-009688?style=flat-square&logo=fastapi&logoColor=white)](engine/server.py)
[![Pocket TTS](https://img.shields.io/badge/TTS-Pocket%20TTS-574AE2?style=flat-square)](engine/tts_engine.py)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow?style=flat-square)](LICENSE)
[![Checks](https://github.com/usmanmahfooz/VoiceForge/actions/workflows/python-checks.yml/badge.svg)](https://github.com/usmanmahfooz/VoiceForge/actions/workflows/python-checks.yml)

[Studio demo](#studio-demo) · [Features](#features) · [Quick start](#quick-start-on-windows) · [Manual setup](#manual-setup) · [API](#api-overview) · [Structure](#project-structure) · [Privacy](#privacy-and-security) · [Deployment](#deployment)

</div>

---

## Studio demo

<img src="docs/voiceforge-studio-demo.jpg" alt="VoiceForge local AI text-to-speech studio displaying a successful Pocket TTS audio generation, selected Alba voice, speed and pitch controls, and playback and download controls" width="100%">

[Listen to an actual generated speech sample (MP3)](https://github.com/usmanmahfooz/VoiceForge/raw/refs/heads/main/docs/voiceforge-demo.mp3). This original demo text was synthesized with the built-in Alba voice using Pocket TTS locally on a Linux CPU, and captured after a successful generation through the web UI. It does not use a cloned voice. Voice cloning requires separate model access and consent.

## Overview

VoiceForge is a desktop-oriented AI text-to-speech application. A local FastAPI backend serves a web interface for
generating audio and managing voices. It is built for local use and can be adapted for hosting after adding
authentication, abuse controls and persistent storage.

## Features

| | |
|---|---|
| **Text-to-speech studio** | Generate audio from text with the configured Pocket TTS engine |
| **Voice library** | Browse and search the built-in voices |
| **Voice cloning** | Create a voice profile from reference audio, when the installed model supports cloning and access is granted |
| **Batch generation** | Submit many text entries and download the audio as a ZIP archive |
| **Audio options** | Speed, pitch, reverb, output format and background music, where supported |
| **Audio history** | View recent generations and download the files |
| **FastAPI backend** | Routes for model status, generation, voices, cloning, history and background music |
| **Windows helpers** | A setup script and a one-click launcher |

## Quick start on Windows

1. Install a supported Python release and make sure `python` works in your terminal.
2. Clone the repository:
   ```powershell
   git clone https://github.com/usmanmahfooz/VoiceForge.git
   cd VoiceForge
   ```
3. Run `Setup.bat` and follow the prompts.
4. When setup finishes, run `VoiceForge.vbs` to start the local server and open the browser.
5. Open [http://127.0.0.1:7860](http://127.0.0.1:7860).

The first model load can take longer, because the engine may need to download model files. If setup fails, check your
Python version and the current Pocket TTS installation instructions.

## Manual setup

Create a virtual environment and install the dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python engine/server.py
```

Then open [http://127.0.0.1:7860](http://127.0.0.1:7860). Audio effects and format conversion may need FFmpeg installed
and on your PATH.

## API overview

The server listens on `127.0.0.1:7860` and allows cross-origin browser requests only from that address.

| Area | Endpoints |
|---|---|
| Status | `GET /api/health`, `GET /api/setup-status`, `GET /api/clone-status` |
| Voices | `GET /api/voices`, `GET /api/voices/{voice_id}`, `GET /api/preview/{voice_id}`, `GET /api/languages` |
| Generation | `POST /api/generate`, `POST /api/batch` |
| Cloning | `POST /api/clone`, `GET /api/cloned-voices`, `DELETE /api/cloned-voices/{voice_id}` |
| History | `GET /api/history`, `GET /api/history/{file_id}/audio`, `GET /api/history/download-all` |
| Background music | `GET /api/bgm`, `POST /api/bgm/upload` |
| Hugging Face access | `POST /api/set-token`, `POST /api/reset-token` (local only, for gated cloning models) |

## Project structure

```text
VoiceForge/
├── engine/
│   ├── server.py             # FastAPI application and API routes
│   ├── tts_engine.py         # Pocket TTS integration
│   └── voice_registry.py     # Built-in and cloned voice metadata
├── static/
│   ├── index.html            # Web interface entry point
│   ├── css/                  # Interface styles
│   ├── js/pages/             # Studio, setup, clone, voices and batch views
│   ├── js/components/        # Navigation, audio player, voice card
│   └── assets/               # Logo and static images
├── tests/                    # Voice registry tests (pytest)
├── data/bgm/                 # Optional local background music
├── requirements.txt
├── requirements-dev.txt
├── preload_model.py
├── Setup.bat
├── VoiceForge.vbs
└── CLOUD_DEPLOYMENT.md
```

## Privacy and security

- Do not commit tokens, passwords, personal voice recordings, cloned voice-state files, generated audio, local logs or
  virtual environments.
- Use reference recordings only with the speaker's permission.
- Review model and dependency licenses before redistribution or commercial use.
- The default server is for local use. Do not expose it publicly without authentication, restricted origins, request
  limits, rate limiting and deployment hardening.
- The local verification screen is not a security boundary or real authentication.

See [SECURITY.md](SECURITY.md) for how to report a vulnerability.

## Deployment

See [CLOUD_DEPLOYMENT.md](CLOUD_DEPLOYMENT.md). Static hosting can serve the frontend but cannot run the Python TTS
backend; a Python-capable service or container is required for full functionality.

## Contributing

Issues and pull requests are welcome; see [CONTRIBUTING.md](CONTRIBUTING.md). For bugs, include your operating system,
Python version, the steps to reproduce and sanitized logs. Never include credentials, private audio or personal data in
an issue.

## License

VoiceForge is released under the [MIT License](LICENSE). Pocket TTS, voice models and other dependencies keep
their own licenses; review them before redistribution or commercial use.

<div align="center">
<sub>Built by <a href="https://usmanmahfooz.github.io/#about">Usman Mahfooz (UsmanWithAi)</a>. If VoiceForge is useful to you, star the repository.</sub>
</div>
