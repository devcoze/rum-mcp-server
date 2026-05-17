"""错误监控相关 MCP Tools"""
from __future__ import annotations

from typing import Optional

from fastmcp import FastMCP

from rum_mcp.mock.error import get_errors
from rum_mcp.models.enums import Env
from rum_mcp.models.error import ErrorLevel


def register(mcp: FastMCP) -> None:

    @mcp.tool()
    def query_errors(
        app_id: Optional[str] = None,
        env: str = "prod",
        level: Optional[str] = None,
        limit: int = 10,
    ) -> list[dict]:
        """
        查询 JS 错误、原生崩溃、Promise 异常等，含错误类型、消息、影响用户数、发生次数。

        Args:
            app_id: 应用 ID。
            env: 环境，默认 prod。
            level: 错误级别，可选 fatal / error / warning，不填返回全部。
            limit: 返回条数，默认 10。
        """
        lvl = ErrorLevel(level) if level else None
        return [d.model_dump(mode="json") for d in get_errors(app_id=app_id, env=Env(env), level=lvl, limit=limit)]

    @mcp.tool()
    def top_errors_by_impact(
        app_id: Optional[str] = None,
        env: str = "prod",
        limit: int = 5,
    ) -> list[dict]:
        """
        按影响用户数降序返回 Top N 错误，快速定位高优先级问题。

        Args:
            app_id: 应用 ID。
            env: 环境，默认 prod。
            limit: Top N 数量，默认 5。
        """
        data = sorted(get_errors(app_id=app_id, env=Env(env), limit=50), key=lambda x: x.affect_users, reverse=True)
        return [d.model_dump(mode="json") for d in data[:limit]]

    @mcp.tool()
    def get_error_detail(error_id: str, app_id: Optional[str] = None) -> dict:
        """
        根据错误 ID 获取单条错误详情，包括堆栈、版本、影响范围。

        Args:
            error_id: 错误 ID（如 err_app_web_001_0003）。
            app_id: 应用 ID（可选，加速查找）。
        """
        data = get_errors(app_id=app_id, limit=50)
        matched = next((e for e in data if e.error_id == error_id), data[0] if data else None)
        return matched.model_dump(mode="json") if matched else {}
