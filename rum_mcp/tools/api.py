"""API 请求监控相关 MCP Tools"""
from __future__ import annotations

from typing import Optional

from fastmcp import FastMCP

from rum_mcp.mock.api import get_api_metrics
from rum_mcp.models.enums import Env


def register(mcp: FastMCP) -> None:

    @mcp.tool()
    def query_api_metrics(
        app_id: Optional[str] = None,
        env: str = "prod",
        limit: int = 10,
    ) -> list[dict]:
        """
        查询前端 API 请求性能，包括平均/P95 响应时长、成功率、请求量、错误量。

        Args:
            app_id: 应用 ID。
            env: 环境，默认 prod。
            limit: 返回接口数量，默认 10。
        """
        return [d.model_dump(mode="json") for d in get_api_metrics(app_id=app_id, env=Env(env), limit=limit)]

    @mcp.tool()
    def find_high_error_rate_apis(
        app_id: Optional[str] = None,
        env: str = "prod",
        min_error_rate: float = 0.01,
    ) -> list[dict]:
        """
        找出错误率高于阈值的接口，帮助定位后端故障或前后端协议问题。

        Args:
            app_id: 应用 ID。
            env: 环境，默认 prod。
            min_error_rate: 最低错误率阈值（0-1），默认 0.01（1%）。
        """
        data = get_api_metrics(app_id=app_id, env=Env(env), limit=20)
        high_err = [d for d in data if d.request_count > 0 and (d.error_count / d.request_count) >= min_error_rate]
        return [d.model_dump(mode="json") for d in sorted(high_err, key=lambda x: x.error_count / x.request_count, reverse=True)]
