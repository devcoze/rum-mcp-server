"""应用管理 MCP Tool"""
from fastmcp import FastMCP

from rum_mcp.mock.data import APPS


def register(mcp: FastMCP) -> None:

    @mcp.tool()
    def list_apps() -> list[dict]:
        """列出所有已接入 RUM 的应用，返回 app_id、名称和平台信息，可作为其他工具的参数来源。"""
        return [
            {"app_id": a["app_id"], "app_name": a["app_name"], "platform": a["platform"].value}
            for a in APPS
        ]
