"""Mock 错误数据"""
from __future__ import annotations

from datetime import datetime, timedelta
from typing import Optional

from rum_mcp.mock.data import PAGES, pick_app, rng
from rum_mcp.models.enums import Env, Platform
from rum_mcp.models.error import ErrorItem, ErrorLevel

_ERROR_POOL: dict[Platform, list[tuple[str, str]]] = {
    Platform.WEB: [
        ("TypeError",           "Cannot read properties of undefined (reading 'map')"),
        ("NetworkError",        "Failed to fetch /api/v1/products"),
        ("SyntaxError",         "Unexpected token '<' in JSON at position 0"),
        ("RangeError",          "Maximum call stack size exceeded"),
        ("UnhandledRejection",  "Promise rejected: timeout after 30000ms"),
    ],
    Platform.ANDROID: [
        ("NullPointerException",            "Attempt to invoke virtual method on a null object reference"),
        ("NetworkOnMainThreadException",    "NetworkOnMainThread in MainActivity.kt:142"),
        ("OutOfMemoryError",                "java.lang.OutOfMemoryError: Java heap space"),
        ("ANR",                             "Application Not Responding on OrderDetailActivity"),
    ],
    Platform.IOS: [
        ("EXC_BAD_ACCESS",          "SIGSEGV in -[ProductViewController loadData]"),
        ("NSInvalidArgumentException", "unrecognized selector sent to instance"),
        ("NSURLErrorDomain",        "The network connection was lost. (Code=-1005)"),
    ],
    Platform.MINIPROGRAM: [
        ("TypeError",       "Cannot read property 'data' of undefined"),
        ("NetworkError",    "request:fail timeout"),
        ("RenderError",     "Component render failed: pages/product/list"),
    ],
}


def get_errors(
    app_id: Optional[str] = None,
    env: Env = Env.PROD,
    level: Optional[ErrorLevel] = None,
    limit: int = 10,
) -> list[ErrorItem]:
    app = pick_app(app_id)
    pool = _ERROR_POOL.get(app["platform"], _ERROR_POOL[Platform.WEB])
    pages = PAGES.get(app["platform"], PAGES[Platform.WEB])
    results = []
    for i in range(min(limit, len(pool) * 2)):
        err_type, err_msg = rng.choice(pool)
        lvl = level or rng.choice(list(ErrorLevel))
        now = datetime.now()
        results.append(ErrorItem(
            error_id=f"err_{app['app_id']}_{i:04d}",
            app_id=app["app_id"],
            app_name=app["app_name"],
            platform=app["platform"],
            env=env,
            error_type=err_type,
            error_message=err_msg,
            stack_trace=f"at {err_type} ({app['app_name']}:{rng.randint(10, 500)})",
            page=rng.choice(pages),
            level=lvl,
            count=rng.randint(1, 2000),
            affect_users=rng.randint(1, 500),
            first_seen=now - timedelta(days=rng.randint(1, 30)),
            last_seen=now - timedelta(hours=rng.randint(0, 24)),
            version=f"1.{rng.randint(0, 9)}.{rng.randint(0, 20)}",
        ))
    return results
