"""综合诊断 MCP Tool"""
from __future__ import annotations

from fastmcp import FastMCP

from rum_mcp.mock.api import get_api_metrics
from rum_mcp.mock.error import get_errors
from rum_mcp.mock.performance import get_app_overview, get_page_performance
from rum_mcp.mock.resource import get_resource_metrics
from rum_mcp.models.enums import Env
from rum_mcp.models.error import ErrorLevel


def register(mcp: FastMCP) -> None:

    @mcp.tool()
    def diagnose_app_health(app_id: str, env: str = "prod") -> dict:
        """
        对指定应用进行整体健康度诊断，汇总性能、错误、资源、API 四个维度的关键指标，
        输出 health_score（0-100）和优先级最高的改进建议。

        Args:
            app_id: 应用 ID（必填）。
            env: 环境，默认 prod。
        """
        _env = Env(env)
        overview  = get_app_overview(app_id=app_id, env=_env)
        perf      = get_page_performance(app_id=app_id, env=_env, limit=10)
        errors    = get_errors(app_id=app_id, env=_env, limit=20)
        resources = get_resource_metrics(app_id=app_id, env=_env, limit=20)
        apis      = get_api_metrics(app_id=app_id, env=_env, limit=10)

        ov = overview[0] if overview else None
        score = 100
        issues: list[str] = []

        if ov:
            if ov.error_rate > 0.02:
                score -= 20
                issues.append(f"错误率偏高：{ov.error_rate:.2%}，建议排查 Top 错误")
            if ov.avg_load_time > 2000:
                score -= 15
                issues.append(f"平均加载时长 {ov.avg_load_time:.0f}ms 超过 2s 基准")
            if ov.crash_rate and ov.crash_rate > 0.003:
                score -= 20
                issues.append(f"崩溃率 {ov.crash_rate:.3%} 偏高，需紧急处理")

        slow_pages = [p for p in perf if p.avg_load_time > 2500]
        if slow_pages:
            score -= 10
            issues.append(f"发现 {len(slow_pages)} 个慢页面（>2500ms）：{', '.join(p.page for p in slow_pages[:3])}")

        fatal_errors = [e for e in errors if e.level == ErrorLevel.FATAL]
        if fatal_errors:
            score -= 15
            issues.append(f"存在 {len(fatal_errors)} 类 Fatal 错误，总影响用户 {sum(e.affect_users for e in fatal_errors)}")

        slow_res = [r for r in resources if r.p95_duration > 2000]
        if slow_res:
            score -= 5
            issues.append(f"{len(slow_res)} 个资源 P95 加载 >2s，建议 CDN 优化")

        low_api = [a for a in apis if a.success_rate < 0.95]
        if low_api:
            score -= 10
            issues.append(f"{len(low_api)} 个接口成功率低于 95%")

        score = max(0, score)
        return {
            "app_id":          app_id,
            "env":             env,
            "health_score":    score,
            "level":           "healthy" if score >= 80 else "warning" if score >= 60 else "critical",
            "overview":        ov.model_dump(mode="json") if ov else None,
            "issues":          issues,
            "recommendations": issues[:3] if issues else ["当前应用运行状况良好，暂无明显问题"],
        }
