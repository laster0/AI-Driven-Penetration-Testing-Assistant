"""
Simple in-memory cache for Ultra Security — tool output caching to avoid
redundant expensive operations.
"""

import logging
from typing import Any, Dict, Optional

logger = logging.getLogger(__name__)


class SimpleCache:
    """Simple LRU-style cache for tool execution results"""

    def __init__(self, max_size: int = 100):
        self.max_size = max_size
        self._store: Dict[str, Any] = {}
        self.hits = 0
        self.misses = 0
        self.evictions = 0

    def get(self, key: str) -> Optional[Any]:
        """Get a value from the cache"""
        if key in self._store:
            self.hits += 1
            return self._store[key]
        self.misses += 1
        return None

    def set(self, key: str, value: Any) -> None:
        """Set a value in the cache, evicting oldest if at capacity"""
        if len(self._store) >= self.max_size:
            self._store.pop(next(iter(self._store)))
            self.evictions += 1
        self._store[key] = value

    def clear(self) -> None:
        """Clear all cache entries"""
        self.evictions += len(self._store)
        self._store.clear()

    def stats(self) -> Dict[str, Any]:
        """Get cache statistics"""
        total = self.hits + self.misses
        return {
            "hits": self.hits,
            "misses": self.misses,
            "hit_rate": round(self.hits / total, 3) if total else 0.0,
            "size": len(self._store),
            "max_size": self.max_size,
            "evictions": self.evictions,
        }
