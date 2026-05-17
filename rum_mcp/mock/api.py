"""Mock API 请求数据"""
from __future__ import annotations

from datetime import datetime, timedelta
from typing import Optional

from rum_mcp.mock.data import API_URLS, pick_app, rng
from rum_mcp.models.api import ApiMetric
from rum_mcp.models.enums import Env


def get_api_metrics(
    app_id: Optional[str] = None,
    env: Env = Env.PROD,
    limit: int = 10,
) -> list[ApiMetric]:
    app = pick_app(app_id)
    now = datetime.now()
    results = []
    for url in API_URLS[:limit]:
        avg_d = round(rng.uniform(80, 2000), 1)
        results.append(ApiMetric(
            app_id=app["app_id"],
            app_name=app["app_name"],
            platform=app["platform"],
            env=env,
            url=url,
            method=rng.choice(["GET", "POST", "PUT"]),
            avg_duration=avg_d,
            p95_duration=round(avg_d * rng.uniform(1.5, 3.0), 1),
            success_rate=round(rng.uniform(0.92, 0.9999), 4),
            request_count=rng.randint(500, 100000),
            error_count=rng.randint(0, 200),
            timestamp=now - timedelta(minutes=rng.randint(0, 60)),
        ))
    return results
