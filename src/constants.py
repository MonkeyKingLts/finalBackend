import os
from urllib.parse import quote

# 默认用户头像：青色圆环 + 米色底 + 蓝色人物剪影（通用占位头像）。
# 使用内联 SVG data URI，无外部依赖，离线可用，等同于产品需求中的“第二张占位图”。
# 可通过环境变量 DEFAULT_AVATAR_URL 覆盖。
_PLACEHOLDER_AVATAR_SVG = (
    '<svg xmlns="http://www.w3.org/2000/svg" width="256" height="256" '
    'viewBox="0 0 256 256">'
    '<defs><clipPath id="a"><circle cx="128" cy="128" r="110"/></clipPath></defs>'
    '<circle cx="128" cy="128" r="126" fill="#5cc4d4"/>'
    '<circle cx="128" cy="128" r="110" fill="#ece6d5"/>'
    '<g clip-path="url(#a)" fill="#5b7bb4">'
    '<circle cx="128" cy="102" r="42"/>'
    '<ellipse cx="128" cy="214" rx="70" ry="54"/>'
    "</g></svg>"
)

DEFAULT_AVATAR_DATA_URI = "data:image/svg+xml," + quote(_PLACEHOLDER_AVATAR_SVG)

DEFAULT_AVATAR_URL = os.getenv("DEFAULT_AVATAR_URL", DEFAULT_AVATAR_DATA_URI)
