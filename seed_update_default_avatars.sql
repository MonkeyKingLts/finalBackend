-- 将所有用户头像统一设置为通用占位头像（青环+米底+蓝色人物剪影内联 SVG）
-- 与 src/constants.py 中的 DEFAULT_AVATAR_URL 保持一致；无外部依赖，离线可用。
PRAGMA foreign_keys = ON;

UPDATE users
SET avatar_url = 'data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A//www.w3.org/2000/svg%22%20width%3D%22256%22%20height%3D%22256%22%20viewBox%3D%220%200%20256%20256%22%3E%3Cdefs%3E%3CclipPath%20id%3D%22a%22%3E%3Ccircle%20cx%3D%22128%22%20cy%3D%22128%22%20r%3D%22110%22/%3E%3C/clipPath%3E%3C/defs%3E%3Ccircle%20cx%3D%22128%22%20cy%3D%22128%22%20r%3D%22126%22%20fill%3D%22%235cc4d4%22/%3E%3Ccircle%20cx%3D%22128%22%20cy%3D%22128%22%20r%3D%22110%22%20fill%3D%22%23ece6d5%22/%3E%3Cg%20clip-path%3D%22url%28%23a%29%22%20fill%3D%22%235b7bb4%22%3E%3Ccircle%20cx%3D%22128%22%20cy%3D%22102%22%20r%3D%2242%22/%3E%3Cellipse%20cx%3D%22128%22%20cy%3D%22214%22%20rx%3D%2270%22%20ry%3D%2254%22/%3E%3C/g%3E%3C/svg%3E',
    updated_at = datetime('now');
