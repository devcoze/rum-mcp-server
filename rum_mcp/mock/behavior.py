"""Mock 用户行为与会话数据"""
from __future__ import annotations

from datetime import datetime, timedelta
from typing import Optional

from rum_mcp.mock.data import BROWSERS, DEVICES, PAGES, REGIONS, pick_app, rng
from rum_mcp.models.enums import Env, Platform
from rum_mcp.models.behavior import SessionSummary, UserAction, UserActionType


def get_user_actions(
    app_id: Optional[str] = None,
    session_id: Optional[str] = None,
    env: Env = Env.PROD,
    limit: int = 20,
) -> list[UserAction]:
    app = pick_app(app_id)
    sid = session_id or f"sess_{rng.randint(100000, 999999)}"
    pages = PAGES.get(app["platform"], PAGES[Platform.WEB])
    now = datetime.now()
    results = []
    for i in range(limit):
        atype = rng.choice(list(UserActionType))
        results.append(UserAction(
            action_id=f"act_{sid}_{i:04d}",
            session_id=sid,
            user_id=f"u_{rng.randint(10000, 99999)}",
            app_id=app["app_id"],
            platform=app["platform"],
            env=env,
            action_type=atype,
            target=(
                f"btn-{rng.choice(['buy', 'add-cart', 'search', 'login', 'submit'])}"
                if atype == UserActionType.CLICK else None
            ),
            page=rng.choice(pages),
            timestamp=now - timedelta(minutes=rng.randint(0, 120)),
            duration=round(rng.uniform(10, 3000), 1) if atype != UserActionType.PAGE_VIEW else None,
        ))
    return results


def get_sessions(
    app_id: Optional[str] = None,
    env: Env = Env.PROD,
    limit: int = 10,
) -> list[SessionSummary]:
    app = pick_app(app_id)
    now = datetime.now()
    results = []
    for i in range(limit):
        start = now - timedelta(hours=rng.randint(0, 48), minutes=rng.randint(0, 59))
        dur = rng.uniform(30, 1800)
        os_name = (
            "iOS" if app["platform"] == Platform.IOS
            else "Android" if app["platform"] == Platform.ANDROID
            else "macOS"
        )
        results.append(SessionSummary(
            session_id=f"sess_{app['app_id']}_{i:06d}",
            user_id=f"u_{rng.randint(10000, 99999)}",
            app_id=app["app_id"],
            platform=app["platform"],
            env=env,
            start_time=start,
            end_time=start + timedelta(seconds=dur),
            duration=round(dur, 1),
            page_views=rng.randint(1, 20),
            actions=rng.randint(2, 100),
            errors=rng.randint(0, 5),
            device=rng.choice(DEVICES),
            os=f"{os_name} {rng.randint(12, 17)}",
            browser=rng.choice(BROWSERS) if app["platform"] == Platform.WEB else None,
            region=rng.choice(REGIONS),
            network_type=rng.choice(["4G", "5G", "WiFi", "3G"]),
        ))
    return results
