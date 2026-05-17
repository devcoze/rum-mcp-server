"""资源加载相关 MCP Tools"""
from __future__ import annotations

from typing import Optional

from fastmcp import FastMCP

from rum_mcp.mock.resource import get_resource_metrics
from rum_mcp.models.enums import Env
from rum_mcp.models.resource import ResourceType


def register(mcp: FastMCP) -> None:

    @mcp.tool()
    def query_resource_metrics(
        app_id: Optional[str] = None,
        env: str = "prod",
        resource_type: Optional[str] = None,
        limit: int = 10,
    ) -> list[dict]:
        """
        查询静态资源（JS/CSS/图片/字体）和 XHR/Fetch 加载性能，含平均/P95 耗时、成功率、资源大小。

        Args:
            app_id: 应用 ID。
            env: 环境，默认 prod。
            resource_type: 可选 script / stylesheet / image / font / xhr / fetch / other。
            limit: 返回条数，默认 10。
        """
        rtype = ResourceType(resource_type) if resource_type else None
        return [d.model_dump(mode="json") for d in get_resource_metrics(app_id=app_id, env=Env(env), resource_type=rtype, limit=limit)]

    @mcp.tool()
    def find_slow_resources(
        app_id: Optional[str] = None,
        env: str = "prod",
        threshold_ms: float = 1000.0,
        limit: int = 10,
    ) -> list[dict]:
        """
        找出 P95 加载时长超过阈值的慢资源，辅助 CDN 优化和资源瘦身。

        Args:
            app_id: 应用 ID。
            env: 环境，默认 prod。
            threshold_ms: P95 慢资源阈值（ms），默认 1000。
            limit: 最多返回条数，默认 10。
        """
        data = get_resource_metrics(app_id=app_id, env=Env(env), limit=50)
        slow = sorted([d for d in data if d.p95_duration >= threshold_ms], key=lambda x: x.p95_duration, reverse=True)
        return [d.model_dump(mode="json") for d in slow[:limit]]
