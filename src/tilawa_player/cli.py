"""Application entry point for TilawaPlayer."""

from __future__ import annotations

import argparse

from .tui import TilawaTUI


def main() -> int:
    parser = argparse.ArgumentParser(
        description="TilawaPlayer - Quran recitations in your terminal"
    )
    parser.add_argument(
        "--legacy",
        action="store_true",
        help="Use the original line-based interface.",
    )
    args = parser.parse_args()

    if args.legacy:
        from core import run as run_legacy

        run_legacy()
        return 0

    while True:
        selection = TilawaTUI().run()
        if selection is None:
            return 0

        mode, reciter, surah_number = selection
        surah_id = f"{surah_number:03d}"
        try:
            if mode == "stream":
                from player import play_surah

                user_action = play_surah(reciter.base_url, surah_id)
            else:
                from downloader import download_surah

                user_action = download_surah(
                    reciter.base_url, str(reciter.id), surah_id
                )
        except KeyboardInterrupt:
            user_action = "r"
        except Exception as error:
            try:
                from logger import log_error

                log_error()
            except Exception:
                pass
            print(f"\nTilawaPlayer could not complete that action: {error}")
            user_action = input(
                "Press Enter to return to the library, or type q to quit: "
            )

        if str(user_action).strip().lower() == "q":
            return 0


if __name__ == "__main__":
    raise SystemExit(main())
