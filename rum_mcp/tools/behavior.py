"""用户行为相关 MCP Tools"""
from __future__ import annotations

from typing import Optional

from fastmcp import FastMCP

from rum_mcp.mock.behavior import get_sessions, get_user_actions
from rum_mcp.models.enums import Env


def register(mcp: FastMCP) -> None:

    @mcp.tool()
    def query_user_actions(
        app_id: Optional[str] = None,
        session_id: Optional[str] = None,
        env: str = "prod",
        limit: int = 20,
    ) -> list[dict]:
        """
        查询用户操作行为记录（点击、输入、页面浏览、滚动等），支持按 Session 过滤，还原用户操作路径。

        Args:
            app_id: 应用 ID。
            session_id: 会话 ID，指定后只返回该会话的行为序列。
            env: 环境，默认 prod。
            limit: 返回条数，默认 20。
        """
        return [d.model_dump(mode="json") for d in get_user_actions(app_id=app_id, session_id=session_id, env=Env(env), limit=limit)]

    @mcp.tool()
    def query_sessions(
        app_id: Optional[str] = None,
        env: str = "prod",
        limit: int = 10,
    ) -> list[dict]:
        """
        查询用户会话列表，包含会话时长、页面访问数、操作数、错误数、设备信息和地区。

        Args:
            app_id: 应用 ID。
            env: 环境，默认 prod。
            limit: 返回条数，默认 10。
        """
        return [d.model_dump(mode="json") for d in get_sessions(app_id=app_id, env=Env(env), limit=limit)]
