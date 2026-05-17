"""通用枚举定义"""
from enum import Enum


class Platform(str, Enum):
    WEB = "web"
    ANDROID = "android"
    IOS = "ios"
    MINIPROGRAM = "miniprogram"


class Env(str, Enum):
    PROD = "prod"
    PRE = "pre"
    TEST = "test"
