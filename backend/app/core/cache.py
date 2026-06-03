"""Cache TTL em memória, simples e type-safe.

Usado para respeitar limites de taxa de fontes externas (ex.: Space-Track),
que penaliza buscas repetidas dos mesmos dados em janelas curtas. Dados de
órbita (GP/TLE) e previsões (TIP) mudam devagar, então um TTL alto evita
requisições redundantes sem perder frescor relevante.
"""

import time
from dataclasses import dataclass

_MISS = object()


@dataclass(frozen=True)
class _Entry[V]:
    value: V
    expires_at: float


class TTLCache[K, V]:
    """Cache chave→valor com expiração por entrada (relógio monotônico)."""

    def __init__(self) -> None:
        self._store: dict[K, _Entry[V]] = {}

    def get(self, key: K) -> V | object:
        """Retorna o valor cacheado ou o sentinela ``MISS`` se ausente/expirado.

        Diferencia ausência de um valor cacheado que por acaso seja ``None``.
        """
        entry = self._store.get(key)
        if entry is None:
            return _MISS
        if entry.expires_at <= time.monotonic():
            del self._store[key]
            return _MISS
        return entry.value

    def set(self, key: K, value: V, ttl_seconds: float) -> None:
        self._store[key] = _Entry(value, time.monotonic() + ttl_seconds)

    def clear(self) -> None:
        self._store.clear()

    @staticmethod
    def is_miss(value: V | object) -> bool:
        return value is _MISS


MISS = _MISS
