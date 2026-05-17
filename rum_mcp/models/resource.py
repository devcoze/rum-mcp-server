"""资源加载相关模型"""
from __future__ import annotations

from datetime import datetime
from enum import Enum

from pydantic import BaseModel, Field

from rum_mcp.models.enums import Platform, Env


class ResourceType(str, Enum):
    SCRIPT = "script"
    STYLESHEET = "stylesheet"
    IMAGE = "image"
    FONT = "font"
    XHR = "xhr"
    FETCH = "fetch"
    OTHER = "other"


class ResourceMetric(BaseModel):
    app_id: str
    app_name: str
    platform: Platform
    env: Env
    resource_url: str
    resource_type: ResourceType
    avg_duration: float = Field(..., description="平均加载时长 (ms)")
    p95_duration: float = Field(..., description="P95 加载时长 (ms)")
    success_rate: float = Field(..., description="成功率 (0-1)")
    request_count: int
    avg_size: float = Field(..., description="平均资源大小 (KB)")
    timestamp: datetime
