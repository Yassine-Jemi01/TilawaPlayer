from tilawa_player.catalog import (
    RECITERS,
    RECITERS_BY_ID,
    parse_surah_number,
    search_reciters,
)


def test_catalog_contains_thirty_unique_reciters():
    assert len(RECITERS) == 30
    assert sorted(RECITERS_BY_ID) == list(range(1, 31))
    assert all(reciter.base_url.startswith("https://") for reciter in RECITERS)


def test_surah_numbers_are_validated():
    assert parse_surah_number("1") == 1
    assert parse_surah_number("114") == 114
    assert parse_surah_number("0") is None
    assert parse_surah_number("115") is None
    assert parse_surah_number("not a number") is None


def test_reciter_search_requires_all_terms():
    assert [r.id for r in search_reciters("mishary alafasy")] == [4]
    assert [r.id for r in search_reciters("18 jalil")] == [18]
    assert search_reciters("a name that does not exist") == ()
