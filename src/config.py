# Copyright (C) 2026 Mohssine
# SPDX-License-Identifier: GPL-3.0-only

"""Runtime settings and compatibility exports for the original modules."""

from tilawa_player.catalog import RECITERS

appName = "TilawaPlayer"

COLOR_GREEN = "\033[32m"
COLOR_YELLOW = "\033[33m"
COLOR_RED = "\033[31m"
COLOR_RESET = "\033[0m"

timeoutCfg = 5
chunkDownload = 65536

reciters_urls = {str(reciter.id): reciter.base_url for reciter in RECITERS}


def _format_reciters() -> str:
    """Build the legacy two-column reciter list from structured metadata."""
    lines = [f"{COLOR_YELLOW}╭{'─' * 71}╮{COLOR_RESET}"]
    for index in range(15):
        left = RECITERS[index]
        right = RECITERS[index + 15]
        left_text = f"[{left.id:2}] {left.name}"
        right_text = f"[{right.id:2}] {right.name}"
        lines.append(
            f"{COLOR_YELLOW}│{COLOR_GREEN} {left_text:<33} │ {right_text:<33} {COLOR_YELLOW}│{COLOR_RESET}"
        )
    lines.append(f"{COLOR_YELLOW}╰{'─' * 71}╯{COLOR_RESET}")
    return "\n".join(lines)


reciters = _format_reciters()
