"""Structured reciter metadata for TilawaPlayer.

Original reciter names and URLs are retained from the upstream project.
Copyright (C) 2026 Mohssine
SPDX-License-Identifier: GPL-3.0-only
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable


@dataclass(frozen=True, slots=True)
class Reciter:
    id: int
    name: str
    base_url: str

    def surah_url(self, surah_number: int) -> str:
        number = parse_surah_number(str(surah_number))
        if number is None:
            raise ValueError("Surah number must be between 1 and 114.")
        return f"{self.base_url}{number:03d}.mp3"


RECITERS: tuple[Reciter, ...] = (
    Reciter(1, "Abdul Basit Abdus Samad", "https://server7.mp3quran.net/basit/"),
    Reciter(2, "Mahmoud Khalil Al-Husary", "https://server13.mp3quran.net/husr/"),
    Reciter(3, "Mohamed Siddiq Al-Minshawi", "https://server10.mp3quran.net/minsh/"),
    Reciter(4, "Mishary Rashid Alafasy", "https://server8.mp3quran.net/afs/"),
    Reciter(5, "Maher Al-Muaiqly", "https://server12.mp3quran.net/maher/"),
    Reciter(6, "Yasser Al-Dosari", "https://server11.mp3quran.net/yasser/"),
    Reciter(7, "Saad Al-Ghamdi", "https://server7.mp3quran.net/s_gmd/"),
    Reciter(8, "Saud Al-Shuraim", "https://server7.mp3quran.net/shur/"),
    Reciter(9, "Ahmed Al-Ajmi", "https://server10.mp3quran.net/ajm/"),
    Reciter(10, "Abdul Rahman Al-Sudais", "https://server11.mp3quran.net/sds/"),
    Reciter(11, "Abu Bakr Al-Shatri", "https://server11.mp3quran.net/shatri/"),
    Reciter(12, "Muhammad Ayyoub", "https://server8.mp3quran.net/ayyub/"),
    Reciter(13, "Nasser Al-Qatami", "https://server6.mp3quran.net/qtm/"),
    Reciter(14, "Ali Al-Hudhaifi", "https://server9.mp3quran.net/hthfi/"),
    Reciter(15, "Khalifa Al-Tunaiji", "https://server12.mp3quran.net/tnjy/"),
    Reciter(16, "Ali Jaber", "https://server11.mp3quran.net/a_jbr/"),
    Reciter(17, "Bandar Baleela", "https://server6.mp3quran.net/balilah/"),
    Reciter(18, "Khalid Al-Jalil", "https://server10.mp3quran.net/jleel/"),
    Reciter(19, "Abdullah Basfar", "https://server6.mp3quran.net/bsfr/"),
    Reciter(20, "Salah Bukhatir", "https://server8.mp3quran.net/bu_khtr/"),
    Reciter(21, "Abdul Mohsen Al-Qasim", "https://server8.mp3quran.net/qasm/"),
    Reciter(22, "Abdullah Al-Juhany", "https://server13.mp3quran.net/jhn/"),
    Reciter(23, "Salah Al-Budair", "https://server6.mp3quran.net/s_bud/"),
    Reciter(24, "Hani Al-Rifai", "https://server8.mp3quran.net/hani/"),
    Reciter(25, "Mohamed Gibril", "https://server8.mp3quran.net/jbrl/"),
    Reciter(26, "Mahmoud Ali Al-Banna", "https://server8.mp3quran.net/bna/"),
    Reciter(27, "Mustafa Ismail", "https://server8.mp3quran.net/mustafa/"),
    Reciter(28, "Abdul Bari Al-Thubaity", "https://server6.mp3quran.net/thubti/"),
    Reciter(29, "Wadee Al-Yamani", "https://server6.mp3quran.net/wdee3/"),
    Reciter(30, "Khalid Al-Qahtani", "https://server10.mp3quran.net/qht/"),
)

RECITERS_BY_ID = {reciter.id: reciter for reciter in RECITERS}


def search_reciters(query: str, reciters: Iterable[Reciter] = RECITERS) -> tuple[Reciter, ...]:
    """Return reciters matching every search term."""
    terms = query.casefold().split()
    if not terms:
        return tuple(reciters)
    return tuple(
        reciter
        for reciter in reciters
        if all(term in f"{reciter.id} {reciter.name}".casefold() for term in terms)
    )


def parse_surah_number(value: str) -> int | None:
    """Parse a surah number, returning None when it is outside 1..114."""
    try:
        number = int(value.strip())
    except (AttributeError, TypeError, ValueError):
        return None
    return number if 1 <= number <= 114 else None
