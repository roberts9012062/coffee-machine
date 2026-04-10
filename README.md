# Coffee Machine Shop - 全栈电商平台

基于 Flask + Vue 3 的咖啡机在线商城，涵盖用户购物、后台管理、内容运营等完整电商功能。

## 技术栈

| 层级 | 技术 |
|------|------|
| 后端 | Flask + Flask-RESTful + SQLAlchemy + JWT |
| 前端 | Vue 3 (Composition API) + Vite + Tailwind CSS |
| 数据库 | PostgreSQL |
| 部署 | Docker Compose (多阶段构建，单容器交付) |
| 测试 | pytest + SQLite (后端) / Vitest (前端) |

## 功能模块

**用户端** — 商品浏览、分类筛选、购物车、收藏夹、下单、商品评价、主题切换

**管理端** — 商品/分类/订单/用户 CRUD、广告位管理、推荐位管理、页面内容管理、菜单配置、主题配置、系统设置

## 项目结构

```
├── backend/
│   ├── app/__init__.py          # Flask 应用工厂
│   ├── controllers/             # 16 个蓝图控制器 (REST API)
│   ├── models/                  # SQLAlchemy 数据模型
│   ├── config/                  # 数据库配置与初始化
│   ├── utils/                   # 邮件发送、加密工具
│   ├── tests/                   # pytest 测试
│   └── run.py                   # 启动入口
├── frontend/
│   ├── src/
│   │   ├── views/               # 页面组件 (含 AdminDashboard)
│   │   ├── services/api.js      # Axios 统一 API 层
│   │   ├── router/              # Vue Router (含路由守卫)
│   │   ├── composables/         # useTheme, useConfirm, useMessage
│   │   └── store/               # 轻量响应式状态管理
│   └── vite.config.js           # 开发代理 /api → localhost:5000
├── Dockerfile                   # 多阶段构建：前端打包 → Flask 静态服务
├── docker-compose.yml           # PostgreSQL + App
└── init-db.sql                  # 数据库初始化 SQL
```

## 快速开始

### 环境要求

- Python 3.8+, Node.js 16+, PostgreSQL

### 本地开发

**1) 后端**

```bash
cd backend
pip install -r requirements.txt
cp config/db_config_example.py config/db_config.py   # 填入数据库连接信息
python config/init_db.py                               # 初始化表结构
python run.py                                           # 启动 (默认端口 5000)
```

**2) 前端**

```bash
cd frontend
npm install
npm run dev     # 启动开发服务器 (默认端口 3003，自动代理 /api 到后端)
```

### Docker 部署

```bash
docker-compose up -d    # PostgreSQL (5432) + App (3003)
```

生产模式下前端构建产物嵌入 Flask 的 `static/` 目录，单容器同时提供 API 和前端静态文件服务。

## API 概览

所有接口前缀 `/api`，需认证的接口使用 JWT Bearer Token。

| 模块 | 路径前缀 | 说明 |
|------|----------|------|
| 用户 | `/api/users` | 注册、登录、个人信息 |
| 商品 | `/api/products` | 商品 CRUD、搜索 |
| 订单 | `/api/orders` | 下单、订单管理 |
| 分类 | `/api/categories` | 商品分类 |
| 购物车 | `/api/cart` | 购物车操作 |
| 收藏 | `/api/favorites` | 收藏夹 |
| 评价 | `/api/reviews` | 商品评价 |
| 广告 | `/api/ads` | 首页广告位 |
| 推荐 | `/api/featured` | 推荐商品 |
| 页面 | `/api/pages` | 内容页面 |
| 菜单 | `/api/menus` | 导航菜单 |
| 主题 | `/api/themes` | 主题配置 |
| 系统 | `/api/system` | 系统设置 |

## 许可证

[MIT](LICENSE)
