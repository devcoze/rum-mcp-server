"""用户行为与会话相关模型"""
from __future__ import annotations

from datetime import datetime
from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field

from rum_mcp.models.enums import Platform, Env


class UserActionType(str, Enum):
    CLICK = "click"
    INPUT = "input"
    PAGE_VIEW = "page_view"
    SCROLL = "scroll"
    CUSTOM = "custom"


class UserAction(BaseModel):
    action_id: str
    session_id: str
    user_id: Optional[str] = None
    app_id: str
    platform: Platform
    env: Env
    action_type: UserActionType
    target: Optional[str] = Field(None, description="操作目标元素或名称")
    page: str
    timestamp: datetime
    duration: Optional[float] = Field(None, description="操作耗时 (ms)")
    extra: Optional[dict] = None


class SessionSummary(BaseModel):
    session_id: str
    user_id: Optional[str] = None
    app_id: str
    platform: Platform
    env: Env
    start_time: datetime
    end_time: datetime
    duration: float = Field(..., description="会话时长 (s)")
    page_views: int
    actions: int
    errors: int
    device: str
    os: str
    browser: Optional[str] = None
    region: str
    network_type: Optional[str] = None
