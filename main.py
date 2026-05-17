"""
RUM MCP Server 入口
运行方式：
  stdio 模式（AI 客户端接入）: python main.py
  调试模式（FastMCP Inspector）: fastmcp dev main.py
"""
from fastmcp import FastMCP

from rum_mcp.tools import register_tools
from rum_mcp.resources import register_resources

# 创建 MCP Server 实例
mcp = FastMCP(
    name="观云 RUM MCP Server",
    instructions=(
        "你是观云 RUM（Real User Monitoring）平台的数据分析专家。"
        "你可以查询 Web、Android、iOS、微信小程序等多平台的用户性能数据、JS/原生错误、"
        "资源加载指标、API 请求监控及用户行为序列，帮助开发和运营团队快速发现并定位问题。"
        "当前数据为 Mock 演示数据，后期将对接观云 RUM 后端 API。"
    ),
)

# 注册工具和资源
register_tools(mcp)
register_resources(mcp)

if __name__ == "__main__":
    mcp.run()
