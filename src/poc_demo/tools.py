"""Read-only lookup tool backed by a synthetic JSON fixture."""

from __future__ import annotations

import json
from typing import Any

from .config import get_settings


def lookup_record(record_id: str) -> dict[str, Any] | None:
    data_path = get_settings().data_path
    records: dict[str, dict[str, Any]] = json.loads(data_path.read_text(encoding="utf-8"))
    return records.get(record_id)
