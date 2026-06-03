from datetime import UTC, datetime

import pytest

import app.services.ingest as ingest_module
from app.core.cache import TTLCache
from app.core.config import Settings
from app.services.ingest import SpaceTrackClient, _normalize_lon, _parse_spacetrack_datetime


def test_parse_spacetrack_datetime_as_utc() -> None:
    assert _parse_spacetrack_datetime("2026-05-28 03:00:00") == datetime(
        2026,
        5,
        28,
        3,
        0,
        tzinfo=UTC,
    )


def test_parse_spacetrack_datetime_handles_missing_value() -> None:
    assert _parse_spacetrack_datetime(None) is None


def test_normalize_lon_to_wgs84_range() -> None:
    assert _normalize_lon(347.8) == -12.2
    assert _normalize_lon(163.1) == 163.1


@pytest.fixture(autouse=True)
def _clear_ingest_caches():
    ingest_module._GP_CACHE.clear()
    ingest_module._TIP_CACHE.clear()
    yield
    ingest_module._GP_CACHE.clear()
    ingest_module._TIP_CACHE.clear()


def _fake_tip(norad_id: int) -> dict[str, str]:
    return {
        "ID": str(norad_id),
        "NORAD_CAT_ID": str(norad_id),
        "DECAY_EPOCH": "2026-06-10 12:00:00",
        "WINDOW": "120",
        "LAT": "-15.0",
        "LON": "-47.0",
    }


def _fake_gp(norad_id: int) -> dict[str, str]:
    return {
        "NORAD_CAT_ID": str(norad_id),
        "OBJECT_NAME": f"OBJ {norad_id}",
        "OBJECT_TYPE": "DEBRIS",
        "COUNTRY_CODE": "US",
        "TLE_LINE1": "1 line",
        "TLE_LINE2": "2 line",
    }


@pytest.mark.asyncio
async def test_gp_fetch_is_batched_and_cached(monkeypatch) -> None:
    settings = Settings(spacetrack_user="u", spacetrack_pass="p")
    client = SpaceTrackClient(settings)
    gp_calls: list[list[int]] = []

    async def fake_login(self, _client) -> None:
        return None

    async def fake_query_tips(self, _client, limit):
        return [_fake_tip(100), _fake_tip(200), _fake_tip(300)]

    async def fake_query_gp_batch(self, norad_ids, _client):
        gp_calls.append(list(norad_ids))
        return {nid: _fake_gp(nid) for nid in norad_ids}

    monkeypatch.setattr(SpaceTrackClient, "login", fake_login)
    monkeypatch.setattr(SpaceTrackClient, "_query_tips", fake_query_tips)
    monkeypatch.setattr(SpaceTrackClient, "_query_gp_batch", fake_query_gp_batch)

    first = await client.fetch_reentry_candidates(limit=3)
    assert len(first) == 3
    # Um único request GP com a lista completa (não um por objeto).
    assert gp_calls == [[100, 200, 300]]

    # Segunda chamada serve do cache: nenhum request GP novo.
    second = await client.fetch_reentry_candidates(limit=3)
    assert len(second) == 3
    assert gp_calls == [[100, 200, 300]]


def test_ttl_cache_distinguishes_miss_from_none() -> None:
    cache: TTLCache[int, dict | None] = TTLCache()
    assert TTLCache.is_miss(cache.get(1))
    cache.set(1, None, ttl_seconds=60)
    assert not TTLCache.is_miss(cache.get(1))
    assert cache.get(1) is None
