"""指标定义与错误类型文档 Resources"""
from fastmcp import FastMCP


def register(mcp: FastMCP) -> None:

    @mcp.resource(
        uri="rum://docs/metrics",
        name="RUM 指标定义文档",
        description="所有 RUM 监控指标的字段名、含义、单位及采集说明，供 AI 理解数据语义时参考。",
        mime_type="text/markdown",
    )
    def resource_metrics_doc() -> str:
        return """\
# RUM 指标定义文档

## 页面性能指标

| 字段 | 含义 | 单位 |
|------|------|------|
| avg_load_time | 页面平均加载时长（从导航开始到 load 事件） | ms |
| avg_dns_time | DNS 解析平均耗时 | ms |
| avg_tcp_time | TCP 连接平均耗时 | ms |
| avg_ttfb | Time to First Byte，服务器响应首字节时间 | ms |
| avg_render_time | 页面渲染平均耗时 | ms |
| p75_load_time | 加载时长 P75 分位值 | ms |
| p95_load_time | 加载时长 P95 分位值 | ms |
| pv | Page View，页面浏览量 | 次 |

## Web Vitals（仅 Web 平台）

| 字段 | 全称 | 含义 | 单位 |
|------|------|------|------|
| lcp | Largest Contentful Paint | 最大内容元素渲染时间，衡量加载性能 | ms |
| fid | First Input Delay | 首次输入延迟，衡量交互响应速度 | ms |
| cls | Cumulative Layout Shift | 累计布局偏移，衡量视觉稳定性 | 无单位(0-1) |
| fcp | First Contentful Paint | 首次内容绘制 | ms |
| ttfb | Time to First Byte | 首字节时间 | ms |

## 错误指标

| 字段 | 含义 |
|------|------|
| error_type | 错误类型（TypeError / NullPointerException / ANR 等） |
| error_message | 错误描述信息 |
| stack_trace | 堆栈信息 |
| level | 错误级别：fatal（崩溃级）/ error / warning |
| count | 错误发生总次数 |
| affect_users | 受影响的独立用户数 |
| first_seen / last_seen | 首次/最近出现时间 |
| version | 出现该错误的应用版本 |

## 资源加载指标

| 字段 | 含义 | 单位 |
|------|------|------|
| resource_type | 资源类型：script / stylesheet / image / font / xhr / fetch / other | - |
| avg_duration | 平均加载耗时 | ms |
| p95_duration | P95 加载耗时 | ms |
| success_rate | 加载成功率（HTTP 2xx） | 0-1 |
| avg_size | 平均资源体积 | KB |
| request_count | 请求总次数 | 次 |

## API 请求指标

| 字段 | 含义 | 单位 |
|------|------|------|
| avg_duration | 平均响应耗时 | ms |
| p95_duration | P95 响应耗时 | ms |
| success_rate | 请求成功率（非 4xx/5xx） | 0-1 |
| request_count | 请求总量 | 次 |
| error_count | 错误请求量 | 次 |

## 用户 & 会话指标

| 字段 | 含义 |
|------|------|
| uv | Unique Visitor，独立访客数（按设备/用户 ID 去重） |
| pv | Page View，页面浏览总量 |
| session_count | 会话数（一次连续访问为一个 Session） |
| duration | 会话时长（秒） |
| crash_rate | 移动端崩溃率 = 崩溃会话数 / 总会话数 |
| error_rate | 错误率 = 发生错误的 PV 数 / 总 PV 数 |
"""

    @mcp.resource(
        uri="rum://docs/error-types",
        name="RUM 错误类型说明",
        description="各平台常见错误类型的含义、排查思路和处理优先级说明。",
        mime_type="text/markdown",
    )
    def resource_error_types_doc() -> str:
        return """\
# RUM 错误类型说明

## Web 平台

| 错误类型 | 含义 | 常见原因 | 优先级 |
|---------|------|---------|--------|
| TypeError | 类型错误 | 访问 undefined/null 属性、类型不匹配 | 高 |
| NetworkError | 网络请求失败 | 接口 404/500、跨域、超时 | 高 |
| SyntaxError | 语法/解析错误 | JSON 解析失败、接口返回 HTML | 中 |
| RangeError | 范围越界 | 递归溢出、数组越界 | 中 |
| UnhandledRejection | 未捕获 Promise 异常 | async/await 缺少 try-catch | 中 |

## Android 平台

| 错误类型 | 含义 | 优先级 |
|---------|------|--------|
| NullPointerException | 空指针 | 高 |
| ANR | 应用无响应（>5s） | 紧急 |
| OutOfMemoryError | 内存溢出 | 高 |
| NetworkOnMainThreadException | 网络操作在主线程 | 中 |

## iOS 平台

| 错误类型 | 含义 | 优先级 |
|---------|------|--------|
| EXC_BAD_ACCESS | 内存访问异常，野指针 | 紧急 |
| NSInvalidArgumentException | 非法参数 | 高 |
| NSURLErrorDomain | 网络请求错误 | 中 |
| SIGABRT | 程序中止，assert 失败 | 高 |

## 微信小程序

| 错误类型 | 含义 | 优先级 |
|---------|------|--------|
| TypeError | 类型错误 | 高 |
| NetworkError | wx.request 超时/域名未配置 | 高 |
| RenderError | 组件渲染失败 | 中 |
| AppLaunchError | 启动失败，包体过大 | 紧急 |

## 错误级别

| 级别 | 含义 | 处理原则 |
|------|------|---------|
| fatal | 导致崩溃或页面完全不可用 | 立即处理，P0 |
| error | 功能异常但应用未崩溃 | 当日内处理，P1 |
| warning | 潜在问题，不影响核心功能 | 纳入迭代修复，P2 |
"""
