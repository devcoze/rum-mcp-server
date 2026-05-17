"""
rum_mcp.mock - 统一导出所有 Mock 查询函数和公共常量
"""
from rum_mcp.mock.data import APPS, PAGES, pick_app
from rum_mcp.mock.performance import get_app_overview, get_page_performance
from rum_mcp.mock.error import get_errors
from rum_mcp.mock.resource import get_resource_metrics
from rum_mcp.mock.behavior import get_sessions, get_user_actions
from rum_mcp.mock.api import get_api_metrics

__all__ = [
    "APPS",
    "PAGES",
    "pick_app",
    "get_app_overview",
    "get_page_performance",
    "get_errors",
    "get_resource_metrics",
    "get_sessions",
    "get_user_actions",
    "get_api_metrics",
]
