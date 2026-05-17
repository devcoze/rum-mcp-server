"""
rum_mcp.resources - 统一注册入口
"""
from fastmcp import FastMCP

from rum_mcp.resources import config, docs, snapshots


def register_resources(mcp: FastMCP) -> None:
    config.register(mcp)
    docs.register(mcp)
    snapshots.register(mcp)
