# 多阶段构建：前端+后端合并部署
FROM node:20-alpine AS frontend-build

# 构建前端
WORKDIR /frontend
COPY frontend/package*.json ./
RUN npm install
COPY frontend/ ./
RUN npm run build

# 最终运行镜像
FROM python:3.11-slim

# 安装系统依赖
RUN apt-get update && apt-get install -y \
    gcc \
    postgresql-client \
    && rm -rf /var/lib/apt/lists/*

# 设置工作目录
WORKDIR /app

# 复制后端依赖文件并安装
COPY backend/requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

# 复制后端代码
COPY backend/ ./

# 从前端构建阶段复制构建产物到后端的 static 目录
COPY --from=frontend-build /frontend/dist ./static

# 创建上传文件目录
RUN mkdir -p uploads

# 暴露端口（Flask 运行在 5000，但会通过环境变量配置为 3003）
EXPOSE 3003

# 设置环境变量
ENV FLASK_APP=run.py
ENV PYTHONUNBUFFERED=1

# 启动脚本：等待数据库就绪、创建表、导入种子数据、启动应用
COPY docker-entrypoint.sh /docker-entrypoint.sh
RUN chmod +x /docker-entrypoint.sh

ENTRYPOINT ["/docker-entrypoint.sh"]
