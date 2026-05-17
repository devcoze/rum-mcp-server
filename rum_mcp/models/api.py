"""API 请求监控相关模型"""
from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel, Field

from rum_mcp.models.enums import Platform, Env


class ApiMetric(BaseModel):
    app_id: str
    app_name: str
    platform: Platform
    env: Env
    url: str
    method: str
    avg_duration: float = Field(..., description="平均响应时长 (ms)")
    p95_duration: float = Field(..., description="P95 响应时长 (ms)")
    success_rate: float = Field(..., description="成功率 (0-1)")
    request_count: int
    error_count: int
    timestamp: datetime
