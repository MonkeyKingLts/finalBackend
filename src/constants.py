import os

# 默认用户头像：深色底 + 白色剪影风格（UI Avatars CDN，稳定可访问）
# 可通过环境变量 DEFAULT_AVATAR_URL 覆盖
DEFAULT_AVATAR_URL = os.getenv(
    "DEFAULT_AVATAR_URL",
    "https://ui-avatars.com/api/?name=&background=1e293b&color=ffffff&size=256",
)
