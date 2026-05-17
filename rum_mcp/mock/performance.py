"""Mock 性能数据：应用概览 + 页面性能"""
from __future__ import annotations

from datetime import datetime, timedelta
from typing import Optional

from rum_mcp.mock.data import PAGES, pick_app, rng
from rum_mcp.models.enums import Env, Platform
from rum_mcp.models.performance import AppOverview, PagePerformance, WebVitals


def _rand_dt(hours_ago: int = 0) -> datetime:
    base = datetime.now() - timedelta(hours=hours_ago)
    return base - timedelta(minutes=rng.randint(0, 59))


def get_app_overview(
    app_id: Optional[str] = None,
    env: Env = Env.PROD,
    date: Optional[str] = None,
) -> list[AppOverview]:
    from rum_mcp.mock.data import APPS
    apps = [pick_app(app_id)] if app_id else APPS
    target_date = date or datetime.now().strftime("%Y-%m-%d")
    results = []
    for app in apps:
        is_mobile = app["platform"] in (Platform.ANDROID, Platform.IOS)
        results.append(AppOverview(
            app_id=app["app_id"],
            app_name=app["app_name"],
            platform=app["platform"],
            env=env,
            date=target_date,
            uv=rng.randint(5000, 50000),
            pv=rng.randint(20000, 200000),
            session_count=rng.randint(8000, 80000),
            error_count=rng.randint(50, 500),
            error_rate=round(rng.uniform(0.005, 0.03), 4),
            avg_load_time=round(rng.uniform(800, 2500), 1),
            crash_rate=round(rng.uniform(0.001, 0.005), 5) if is_mobile else None,
        ))
    return results


def get_page_performance(
    app_id: Optional[str] = None,
    env: Env = Env.PROD,
    page: Optional[str] = None,
    limit: int = 10,
) -> list[PagePerformance]:
    app = pick_app(app_id)
    pages_pool = PAGES.get(app["platform"], PAGES[Platform.WEB])
    pages = [page] if page else rng.sample(pages_pool, min(limit, len(pages_pool)))
    results = []
    for p in pages:
        is_web = app["platform"] == Platform.WEB
        vitals = WebVitals(
            lcp=round(rng.uniform(1200, 4000), 1),
            fid=round(rng.uniform(10, 120), 1),
            cls=round(rng.uniform(0.01, 0.25), 3),
            fcp=round(rng.uniform(600, 2000), 1),
            ttfb=round(rng.uniform(100, 600), 1),
        ) if is_web else None
        avg_load = round(rng.uniform(600, 3000), 1)
        results.append(PagePerformance(
            app_id=app["app_id"],
            app_name=app["app_name"],
            platform=app["platform"],
            page=p,
            env=env,
            timestamp=_rand_dt(),
            pv=rng.randint(1000, 50000),
            avg_load_time=avg_load,
            avg_dns_time=round(rng.uniform(10, 80), 1),
            avg_tcp_time=round(rng.uniform(20, 150), 1),
            avg_ttfb=round(rng.uniform(80, 400), 1),
            avg_render_time=round(rng.uniform(200, 1200), 1),
            web_vitals=vitals,
            p75_load_time=round(avg_load * rng.uniform(1.2, 1.5), 1),
            p95_load_time=round(avg_load * rng.uniform(1.8, 2.5), 1),
        ))
    return results
