"""Mock 资源加载数据"""
from __future__ import annotations

from datetime import datetime, timedelta
from typing import Optional

from rum_mcp.mock.data import pick_app, rng
from rum_mcp.models.enums import Env
from rum_mcp.models.resource import ResourceMetric, ResourceType

_EXT_MAP = {
    ResourceType.SCRIPT:     "js",
    ResourceType.STYLESHEET: "css",
    ResourceType.IMAGE:      "png",
    ResourceType.FONT:       "woff2",
    ResourceType.XHR:        "json",
    ResourceType.FETCH:      "json",
    ResourceType.OTHER:      "bin",
}


def get_resource_metrics(
    app_id: Optional[str] = None,
    env: Env = Env.PROD,
    resource_type: Optional[ResourceType] = None,
    limit: int = 10,
) -> list[ResourceMetric]:
    app = pick_app(app_id)
    type_pool = [resource_type] if resource_type else list(ResourceType)
    now = datetime.now()
    results = []
    for i in range(limit):
        rtype = rng.choice(type_pool)
        ext = _EXT_MAP.get(rtype, "bin")
        results.append(ResourceMetric(
            app_id=app["app_id"],
            app_name=app["app_name"],
            platform=app["platform"],
            env=env,
            resource_url=f"https://cdn.example.com/static/{rtype.value}/file_{i}.{ext}",
            resource_type=rtype,
            avg_duration=round(rng.uniform(50, 2000), 1),
            p95_duration=round(rng.uniform(500, 5000), 1),
            success_rate=round(rng.uniform(0.90, 1.0), 4),
            request_count=rng.randint(100, 50000),
            avg_size=round(rng.uniform(5, 500), 1),
            timestamp=now - timedelta(minutes=rng.randint(0, 60)),
        ))
    return results
