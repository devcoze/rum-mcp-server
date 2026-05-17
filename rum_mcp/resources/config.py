"""静态配置 Resources：应用列表 + 性能基准阈值"""
from fastmcp import FastMCP

from rum_mcp.mock.data import APPS


def register(mcp: FastMCP) -> None:

    @mcp.resource(
        uri="rum://config/apps",
        name="RUM 应用列表",
        description="所有已接入 RUM 监控的应用，包含 app_id、名称和平台，可作为其他查询的参数来源。",
        mime_type="application/json",
    )
    def resource_apps() -> list[dict]:
        return [
            {"app_id": a["app_id"], "app_name": a["app_name"], "platform": a["platform"].value}
            for a in APPS
        ]

    @mcp.resource(
        uri="rum://config/thresholds",
        name="性能指标基准阈值",
        description="RUM 各性能指标的良好/警告/严重阈值标准，用于判断页面和接口的健康状态。",
        mime_type="application/json",
    )
    def resource_thresholds() -> dict:
        return {
            "page_load_time_ms": {
                "good": 1000, "warning": 2000, "critical": 3000,
                "description": "页面完整加载时长",
            },
            "web_vitals": {
                "lcp_ms":  {"good": 2500, "warning": 4000, "description": "Largest Contentful Paint"},
                "fid_ms":  {"good": 100,  "warning": 300,  "description": "First Input Delay"},
                "cls":     {"good": 0.1,  "warning": 0.25, "description": "Cumulative Layout Shift"},
                "fcp_ms":  {"good": 1800, "warning": 3000, "description": "First Contentful Paint"},
                "ttfb_ms": {"good": 200,  "warning": 500,  "description": "Time to First Byte"},
            },
            "api": {
                "avg_duration_ms": {"good": 500,  "warning": 1000, "critical": 2000},
                "success_rate":    {"good": 0.99, "warning": 0.95, "critical": 0.90},
            },
            "error_rate": {
                "good": 0.005, "warning": 0.01, "critical": 0.03,
                "description": "页面/应用整体错误率",
            },
            "crash_rate": {
                "good": 0.001, "warning": 0.002, "critical": 0.005,
                "description": "移动端崩溃率",
            },
            "resource_p95_ms": {
                "good": 500, "warning": 1000, "critical": 2000,
                "description": "静态资源 P95 加载时长",
            },
        }
