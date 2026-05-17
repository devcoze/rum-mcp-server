"""实时快照 Template Resources"""
from __future__ import annotations

from datetime import datetime

from fastmcp import FastMCP

from rum_mcp.mock.api import get_api_metrics
from rum_mcp.mock.error import get_errors
from rum_mcp.mock.performance import get_app_overview, get_page_performance
from rum_mcp.models.enums import Env
from rum_mcp.models.error import ErrorLevel


def register(mcp: FastMCP) -> None:

    @mcp.resource(
        uri="rum://snapshot/{app_id}",
        name="应用健康快照",
        description="指定应用当前的实时健康快照：概览数据、Top 慢页面、Top 错误、低成功率接口摘要。",
        mime_type="application/json",
    )
    def resource_app_snapshot(app_id: str) -> dict:
        overview  = get_app_overview(app_id=app_id, env=Env.PROD)
        perf      = get_page_performance(app_id=app_id, env=Env.PROD, limit=20)
        errors    = get_errors(app_id=app_id, env=Env.PROD, limit=20)
        apis      = get_api_metrics(app_id=app_id, env=Env.PROD, limit=10)

        ov = overview[0] if overview else None

        slow_pages = [
            {"page": p.page, "avg_load_time": p.avg_load_time, "p95_load_time": p.p95_load_time}
            for p in sorted(perf, key=lambda x: x.avg_load_time, reverse=True)[:3]
        ]
        top_errors = [
            {
                "error_id":      e.error_id,
                "error_type":    e.error_type,
                "error_message": e.error_message[:80],
                "level":         e.level.value,
                "affect_users":  e.affect_users,
                "count":         e.count,
            }
            for e in sorted(errors, key=lambda x: x.affect_users, reverse=True)[:3]
        ]
        low_success_apis = [
            {"url": a.url, "success_rate": a.success_rate, "avg_duration": a.avg_duration}
            for a in apis if a.success_rate < 0.97
        ]

        return {
            "app_id":           app_id,
            "snapshot_time":    datetime.now().isoformat(),
            "overview":         ov.model_dump(mode="json") if ov else None,
            "top_slow_pages":   slow_pages,
            "top_errors":       top_errors,
            "low_success_apis": low_success_apis,
        }

    @mcp.resource(
        uri="rum://snapshot/{app_id}/errors",
        name="应用错误快照",
        description="指定应用当前 Fatal/Error 级别错误快照，按影响用户数排序，快速评估错误影响面。",
        mime_type="application/json",
    )
    def resource_app_errors_snapshot(app_id: str) -> dict:
        fatal  = get_errors(app_id=app_id, env=Env.PROD, level=ErrorLevel.FATAL, limit=10)
        errors = get_errors(app_id=app_id, env=Env.PROD, level=ErrorLevel.ERROR, limit=10)

        def _fmt(items: list) -> list[dict]:
            return sorted(
                [e.model_dump(mode="json") for e in items],
                key=lambda x: x["affect_users"],
                reverse=True,
            )

        return {
            "app_id":        app_id,
            "snapshot_time": datetime.now().isoformat(),
            "fatal":         _fmt(fatal),
            "error":         _fmt(errors),
            "summary": {
                "fatal_count":         len(fatal),
                "fatal_affect_users":  sum(e.affect_users for e in fatal),
                "error_count":         len(errors),
                "error_affect_users":  sum(e.affect_users for e in errors),
            },
        }
