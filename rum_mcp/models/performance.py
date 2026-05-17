"""页面性能相关模型"""
from __future__ import annotations

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field

from rum_mcp.models.enums import Platform, Env


class WebVitals(BaseModel):
    lcp: float = Field(..., description="Largest Contentful Paint (ms)")
    fid: float = Field(..., description="First Input Delay (ms)")
    cls: float = Field(..., description="Cumulative Layout Shift score")
    fcp: float = Field(..., description="First Contentful Paint (ms)")
    ttfb: float = Field(..., description="Time to First Byte (ms)")


class PagePerformance(BaseModel):
    app_id: str
    app_name: str
    platform: Platform
    page: str
    env: Env
    timestamp: datetime
    pv: int = Field(..., description="页面浏览量")
    avg_load_time: float = Field(..., description="平均加载时长 (ms)")
    avg_dns_time: float = Field(..., description="平均 DNS 解析时长 (ms)")
    avg_tcp_time: float = Field(..., description="平均 TCP 连接时长 (ms)")
    avg_ttfb: float = Field(..., description="平均 TTFB (ms)")
    avg_render_time: float = Field(..., description="平均渲染时长 (ms)")
    web_vitals: Optional[WebVitals] = None
    p75_load_time: float = Field(..., description="P75 加载时长 (ms)")
    p95_load_time: float = Field(..., description="P95 加载时长 (ms)")


class AppOverview(BaseModel):
    app_id: str
    app_name: str
    platform: Platform
    env: Env
    date: str
    uv: int = Field(..., description="独立访客数")
    pv: int = Field(..., description="页面浏览量")
    session_count: int
    error_count: int
    error_rate: float = Field(..., description="错误率 (0-1)")
    avg_load_time: float = Field(..., description="平均加载时长 (ms)")
    crash_rate: Optional[float] = Field(None, description="崩溃率（移动端）(0-1)")
