"""性能监控相关 MCP Tools"""
from __future__ import annotations

from typing import Optional

from fastmcp import FastMCP

from rum_mcp.mock.performance import get_app_overview, get_page_performance
from rum_mcp.models.enums import Env


def register(mcp: FastMCP) -> None:

    @mcp.tool()
    def get_overview(
        app_id: Optional[str] = None,
        env: str = "prod",
        date: Optional[str] = None,
    ) -> list[dict]:
        """
        获取应用整体 RUM 概览，包括 UV、PV、错误率、平均加载时长和移动端崩溃率。

        Args:
            app_id: 应用 ID，不填则返回所有应用。
            env: 环境，可选 prod / pre / test，默认 prod。
            date: 日期，格式 YYYY-MM-DD，默认今天。
        """
        return [d.model_dump(mode="json") for d in get_app_overview(app_id=app_id, env=Env(env), date=date)]

    @mcp.tool()
    def query_page_performance(
        app_id: Optional[str] = None,
        env: str = "prod",
        page: Optional[str] = None,
        limit: int = 10,
    ) -> list[dict]:
        """
        查询页面/Activity/小程序页面性能，含加载时长、DNS、TCP、TTFB、渲染时长及 Web Vitals。

        Args:
            app_id: 应用 ID。
            env: 环境，默认 prod。
            page: 页面路径或 Activity 名，不填则返回多个页面。
            limit: 返回条数，默认 10。
        """
        return [d.model_dump(mode="json") for d in get_page_performance(app_id=app_id, env=Env(env), page=page, limit=limit)]

    @mcp.tool()
    def analyze_slow_pages(
        app_id: Optional[str] = None,
        env: str = "prod",
        threshold_ms: float = 2000.0,
        limit: int = 10,
    ) -> list[dict]:
        """
        找出平均加载时长超过阈值的慢页面，按加载时长降序排列，辅助定位性能瓶颈。

        Args:
            app_id: 应用 ID。
            env: 环境，默认 prod。
            threshold_ms: 慢页面阈值（ms），默认 2000。
            limit: 最多返回条数，默认 10。
        """
        data = get_page_performance(app_id=app_id, env=Env(env), limit=limit * 2)
        slow = sorted([d for d in data if d.avg_load_time >= threshold_ms], key=lambda x: x.avg_load_time, reverse=True)
        return [d.model_dump(mode="json") for d in slow[:limit]]
