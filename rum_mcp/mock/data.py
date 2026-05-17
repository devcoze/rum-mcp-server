"""Mock 公共常量：应用列表、页面池、设备列表等"""
import random

from rum_mcp.models.enums import Platform

APPS: list[dict] = [
    {"app_id": "app_web_001",     "app_name": "官网商城",      "platform": Platform.WEB},
    {"app_id": "app_android_001", "app_name": "Android 主 App", "platform": Platform.ANDROID},
    {"app_id": "app_ios_001",     "app_name": "iOS 主 App",     "platform": Platform.IOS},
    {"app_id": "app_mp_001",      "app_name": "微信小程序",     "platform": Platform.MINIPROGRAM},
]

PAGES: dict[Platform, list[str]] = {
    Platform.WEB:         ["/home", "/product/list", "/product/detail", "/cart", "/checkout", "/user/profile"],
    Platform.ANDROID:     ["HomeActivity", "ProductListPage", "OrderDetailPage", "ProfilePage"],
    Platform.IOS:         ["HomeActivity", "ProductListPage", "OrderDetailPage", "ProfilePage"],
    Platform.MINIPROGRAM: ["pages/index/index", "pages/product/list", "pages/order/detail"],
}

REGIONS  = ["上海", "北京", "广东", "浙江", "江苏", "四川", "湖北"]
DEVICES  = ["iPhone 15", "Pixel 8", "Samsung S24", "Huawei Mate 60", "Xiaomi 14"]
BROWSERS = ["Chrome 124", "Safari 17", "Firefox 126", "Edge 124"]

API_URLS = [
    "/api/v1/products",
    "/api/v1/cart",
    "/api/v1/orders",
    "/api/v1/user/profile",
    "/api/v2/search",
    "/api/v1/payment/init",
]

# 全局随机数生成器（固定种子保证 Demo 数据可重现）
rng = random.Random(42)


def pick_app(app_id: str | None = None) -> dict:
    if app_id:
        for a in APPS:
            if a["app_id"] == app_id:
                return a
    return rng.choice(APPS)
