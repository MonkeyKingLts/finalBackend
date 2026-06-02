-- 为所有空头像的老用户写入默认剪影 CDN
PRAGMA foreign_keys = ON;

UPDATE users
SET avatar_url = 'https://ui-avatars.com/api/?name=&background=1e293b&color=ffffff&size=256',
    updated_at = datetime('now')
WHERE avatar_url IS NULL OR trim(avatar_url) = '';
