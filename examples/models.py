"""Typed Python dataclass and CSV/Parquet loader for Shopify & WooCommerce Store Leads & App-Stack Sample Dataset."""

from __future__ import annotations

import csv
from dataclasses import dataclass
from pathlib import Path
from typing import Any, List, Optional


@dataclass
class ApifyBrandsRecord:
    domain: Optional[Any] = None
    brand_name: Optional[Any] = None
    platform: Optional[Any] = None
    business_model: Optional[Any] = None
    sub_niche: Optional[Any] = None
    confidence: Optional[Any] = None
    app_stack_json: Optional[Any] = None
    app_count: Optional[Any] = None
    currency: Optional[Any] = None
    country_hint: Optional[Any] = None
    verified_corporate: Optional[Any] = None
    legal_entity_name: Optional[Any] = None
    legal_entity_type: Optional[Any] = None
    has_b2b_signals: Optional[Any] = None
    has_dropship_signals: Optional[Any] = None
    crawl_id: Optional[Any] = None


def load_sample_csv(path: Path = Path('data/sample.csv')) -> List[ApifyBrandsRecord]:
    with path.open('r', encoding='utf-8', newline='') as f:
        return [ApifyBrandsRecord(**row) for row in csv.DictReader(f)]
