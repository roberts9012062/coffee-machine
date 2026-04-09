-- 数据库初始化脚本
-- 此文件在数据库容器首次启动时自动执行

-- 创建数据库（如果不存在）
-- 注意：由于我们在 docker-compose 中已经通过 POSTGRES_DB 环境变量创建了数据库，
-- 这里只是确保数据库存在

-- 设置时区
SET timezone = 'Asia/Shanghai';

-- 创建扩展（如果需要）
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- 提示信息
SELECT 'Database initialized successfully' AS status;
