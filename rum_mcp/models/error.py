"""错误监控相关模型"""
from __future__ import annotations

from datetime import datetime
from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field

from rum_mcp.models.enums import Platform, Env


class ErrorLevel(str, Enum):
    FATAL = "fatal"
    ERROR = "error"
    WARNING = "warning"


class ErrorItem(BaseModel):
    error_id: str
    app_id: str
    app_name: str
    platform: Platform
    env: Env
    error_type: str = Field(..., description="错误类型，如 TypeError / NetworkError")
    error_message: str
    stack_trace: Optional[str] = None
    page: str
    level: ErrorLevel
    count: int = Field(..., description="发生次数")
    affect_users: int = Field(..., description="影响用户数")
    first_seen: datetime
    last_seen: datetime
    version: str = Field(..., description="应用版本")
