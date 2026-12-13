<div align="center">

# TilawaPlayer

![TilawaPlayer Logo](logo/TilawaPlayer-logo-180.png)

**A focused Quran listening experience in your terminal.**

![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-GPL--3.0--only-green)
![Reciters](https://img.shields.io/badge/Reciters-30-1E8A4C)

</div>

TilawaPlayer is a lightweight terminal Quran player. This repository is a community-maintained fork of [MohssineX/TilawaPlayer](https://github.com/MohssineX/TilawaPlayer), focused on a better keyboard-driven TUI, dependable playback, and a small dependency footprint.

> [!NOTE]
> The TUI is being rebuilt in stages. The new interface currently handles browsing, searching, and selecting a reciter and surah. Streaming and downloads still use the original playback routines; a fully interactive playback screen and transport controls are not implemented yet.

## Current features

- Full-screen terminal interface built with `prompt_toolkit`
- Search 30 reciters by name or number
- Validate and select a surah by number
- Stream or download a selected recitation
- Keep the original line-based interface available with `--legacy`
- No account, telemetry, or background service

Recitations are provided by the [MP3Quran network](https://mp3quran.net/).

## Requirements

- Python 3.11 or newer
- A terminal with UTF-8 and ANSI support
- Internet connection for streaming and downloads

## Install on Linux

Clone this fork:

```bash
git clone https://github.com/Yassine-Jemi01/TilawaPlayer.git
cd TilawaPlayer
```

Run the setup script:

```bash
./setup.sh
```

The script creates a local `.venv`, installs the project there, and launches TilawaPlayer. It does not install Python packages into the system environment or require `sudo pip`.

## Run manually

Create and activate a virtual environment, then install the project:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e .
```

Start the application:

```bash
tilawa-player
```

To use the original line-based interface:

```bash
tilawa-player --legacy
```

## Keyboard controls

| Key | Action |
| --- | --- |
| `1` | Home |
| `2` or `Enter` | Browse reciters |
| `↑` / `↓` | Move through reciters |
| `/` | Focus reciter search |
| `Tab` | Switch between search and results |
| `Enter` | Select a reciter or confirm a surah |
| `S` | Stream the selected surah |
| `D` | Download the selected surah |
| `Esc` | Go back |
| `F10` / `Ctrl+C` | Quit |

## Development

Install development dependencies:

```bash
python -m pip install -e ".[dev]"
```

Run the tests:

```bash
pytest -q
```

## License and attribution

This fork remains licensed under **GNU GPL v3.0 only**. The original project, its reciter data, and existing code were created by [MohssineX](https://github.com/MohssineX). Original copyright notices and licensing information are retained where applicable.

See [LICENSE](LICENSE) for the full license text.
