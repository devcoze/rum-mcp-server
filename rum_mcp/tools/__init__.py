"""
rum_mcp.tools - 统一注册入口
各领域模块各自暴露 register(mcp) 函数，在此统一调用。
"""
from fastmcp import FastMCP

from rum_mcp.tools import app, performance, error, resource, behavior, api, diagnosis


def register_tools(mcp: FastMCP) -> None:
    app.register(mcp)
    performance.register(mcp)
    error.register(mcp)
    resource.register(mcp)
    behavior.register(mcp)
    api.register(mcp)
    diagnosis.register(mcp)
