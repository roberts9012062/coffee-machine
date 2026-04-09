# Docker 部署说明

## 项目架构

- **应用容器 (app)**：前端（Vue3）和后端（Flask）合并在一个容器中
  - 前端：使用 Vite 构建为静态文件，由 Flask 提供服务
  - 后端：Flask API 服务运行在 3003 端口
  - 对外暴露：3003 端口

- **数据库容器 (db)**：PostgreSQL 15
  - 仅在 Docker 内部网络中可访问
  - 自动执行初始化 SQL 脚本
  - 数据持久化到 Docker volume

## 快速启动

### 1. 构建并启动所有服务

```bash
docker-compose up -d --build
```

### 2. 查看日志

```bash
# 查看所有服务日志
docker-compose logs -f

# 只查看应用日志
docker-compose logs -f app

# 只查看数据库日志
docker-compose logs -f db
```

### 3. 访问应用

打开浏览器访问：`http://localhost:3003`

## 常用命令

### 停止服务

```bash
docker-compose down
```

### 停止并删除数据卷

```bash
docker-compose down -v
```

### 重新构建应用

```bash
docker-compose up -d --build app
```

### 进入容器调试

```bash
# 进入应用容器
docker exec -it coffee-machine-app bash

# 进入数据库容器
docker exec -it coffee-machine-db psql -U admin -d coffee_machine_db
```

### 查看数据库

```bash
# 连接数据库
docker exec -it coffee-machine-db psql -U admin -d coffee_machine_db

# 查看所有表
\dt

# 查询示例
SELECT * FROM users;
```

## 数据初始化流程

应用容器启动时会自动执行以下步骤：

1. 等待数据库容器就绪
2. 使用 Flask-SQLAlchemy 创建所有数据表（`db.create_all()`）
3. 执行 `seed_all_data.py` 导入初始数据：
   - 菜单项
   - 快速链接
   - 页面内容
   - 首页版块
   - 系统配置
   - 主题配置
   - 邮件模板

## 环境变量配置

在 `docker-compose.yml` 中可以修改以下环境变量：

### 数据库配置
- `DB_HOST`: 数据库主机（默认：db）
- `DB_PORT`: 数据库端口（默认：5432）
- `DB_NAME`: 数据库名称（默认：coffee_machine_db）
- `DB_USER`: 数据库用户（默认：admin）
- `DB_PASSWORD`: 数据库密码（默认：admin123）

### 应用配置
- `PORT`: 应用端口（默认：3003）
- `DEBUG`: 调试模式（默认：False）
- `SECRET_KEY`: Flask 密钥（生产环境请修改）
- `JWT_SECRET_KEY`: JWT 密钥（生产环境请修改）

## 数据持久化

- 数据库数据存储在 Docker volume `postgres_data` 中
- 上传文件通过 volume 挂载到 `./backend/uploads` 目录

## 故障排查

### 应用无法连接数据库

检查数据库是否就绪：
```bash
docker-compose ps
```

查看数据库日志：
```bash
docker-compose logs db
```

### 重置数据库

```bash
# 停止并删除所有容器和数据卷
docker-compose down -v

# 重新启动
docker-compose up -d --build
```

### 前端资源 404

检查静态文件是否正确构建：
```bash
docker exec -it coffee-machine-app ls -la /app/static
```

## 生产环境建议

1. **修改密钥**：在 `docker-compose.yml` 中修改 `SECRET_KEY` 和 `JWT_SECRET_KEY`
2. **修改数据库密码**：修改 `POSTGRES_PASSWORD` 和 `DB_PASSWORD`
3. **配置域名**：修改 CORS 设置以允许你的域名访问
4. **使用反向代理**：建议在前面加一层 Nginx 或 Traefik
5. **备份数据**：定期备份 `postgres_data` volume
6. **监控日志**：配置日志收集和监控系统

## 开发模式

如果需要在开发模式下运行（支持热重载），可以修改 `docker-compose.yml`：

```yaml
app:
  environment:
    DEBUG: "True"
  volumes:
    - ./backend:/app
    - ./frontend/dist:/app/static
```

然后在本地分别运行前端和后端开发服务器。
