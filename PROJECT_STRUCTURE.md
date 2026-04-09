# 项目结构文档

本文档对本项目进行全面扫描并详细解析其文件结构、功能模块及技术实现。

## 1. 项目概览

本项目是一个全栈 Web 应用，主要功能为咖啡机在线商店。

*   **后端技术栈**：Python, Flask, SQLAlchemy, PostgreSQL, JWT
*   **前端技术栈**：Vue 3, Vite, Vue Router, Tailwind CSS, Axios
*   **数据库**：PostgreSQL

---

## 2. 目录结构树

<details open>
<summary>点击折叠/展开目录树</summary>

```
/ (根目录)
├── backend/ (后端应用目录)
│   ├── app/ (应用工厂)
│   ├── config/ (配置与数据库脚本)
│   ├── controllers/ (API 控制器)
│   ├── models/ (数据模型)
│   ├── tests/ (测试用例)
│   ├── .env (环境变量配置)
│   ├── requirements.txt (Python 依赖)
│   └── run.py (后端启动入口)
├── frontend/ (前端应用目录)
│   ├── public/ (静态资源)
│   ├── src/ (前端源代码)
│   │   ├── components/ (公共组件)
│   │   ├── router/ (路由配置)
│   │   ├── services/ (API 服务)
│   │   └── views/ (页面视图)
│   ├── index.html (前端入口 HTML)
│   ├── package.json (前端依赖与脚本)
│   ├── vite.config.js (Vite 配置)
│   └── tailwind.config.js (Tailwind 配置)
├── create_db.py (数据库初始化脚本)
├── 数据库.md (数据库说明文档)
└── test_*.py (各类测试脚本)
```

</details>

---

## 3. 详细文件解析

### 3.1 根目录 `/`

| 文件/目录 | 类型 | 功能说明 | 备注 |
| :--- | :--- | :--- | :--- |
| `backend/` | 目录 | 存放所有后端 Python 代码 | 核心业务逻辑 |
| `frontend/` | 目录 | 存放所有前端 Vue 代码 | 用户界面 |
| `create_db.py` | 脚本 | 初始化数据库结构和种子数据 | **注意**：运行前需配置数据库连接 |
| `reset_admin_password.py` | 脚本 | 重置管理员密码工具 | 运维工具 |
| `test_api.py` | 脚本 | API 接口测试脚本 | 用于快速验证接口可用性 |
| `test_login.py` | 脚本 | 登录流程测试脚本 | 专门测试认证流程 |
| `test_admin_api.py` | 脚本 | 管理员接口测试脚本 | 测试权限控制 |
| `数据库.md` | 文档 | 数据库设计文档 | 包含表结构说明 |

### 3.2 后端目录 `/backend`

**主要功能**：提供 RESTful API，处理业务逻辑，管理数据库交互。

#### 核心文件与目录

*   **`run.py`**
    *   **路径**：`/backend/run.py`
    *   **功能**：后端应用的启动入口。
    *   **说明**：调用 `create_app()` 创建 Flask 实例并运行。支持通过环境变量配置端口和调试模式。

*   **`app/__init__.py`**
    *   **路径**：`/backend/app/__init__.py`
    *   **功能**：Flask 应用工厂。
    *   **说明**：初始化 Flask, SQLAlchemy, JWT, Migrate, CORS 等扩展；注册所有 Blueprints (路由)。

*   **`config/`**
    *   `init_db.py`: 数据库初始化逻辑，包含连接 PostgreSQL 和执行 SQL 脚本的代码。
    *   `schema.sql`: 数据库建表 SQL 语句，定义了 users, products, orders 等表结构。

*   **`models/` (数据模型)**
    *   `user.py`: 用户模型 (User)，对应 `users` 表。
    *   `product.py`: 商品模型 (Product)，对应 `products` 表。
    *   `order.py`: 订单模型 (Order, OrderItem)，对应 `orders`, `order_items` 表。
    *   `category.py`: 分类模型 (Category)，对应 `categories` 表。
    *   `review.py`: 评价模型 (Review)，对应 `reviews` 表。

*   **`controllers/` (API 控制器)**
    *   `user_controller.py`: 处理用户注册、登录、个人信息管理。
    *   `product_controller.py`: 处理商品列表、详情查询。
    *   `order_controller.py`: 处理下单、订单查询。
    *   `category_controller.py`: 处理分类查询。
    *   `review_controller.py`: 处理商品评价。

*   **其他文件**
    *   `requirements.txt`: Python 依赖列表。
    *   `.env`: 环境变量文件（数据库 URL, JWT 密钥等）。**注意：勿提交到版本控制**。

### 3.3 前端目录 `/frontend`

**主要功能**：构建单页应用 (SPA)，与用户交互并调用后端 API。

#### 核心文件与目录

*   **配置文件**
    *   `vite.config.js`: Vite 构建工具配置。
    *   `tailwind.config.js`: Tailwind CSS 样式框架配置。
    *   `package.json`: 定义项目依赖 (Vue 3, Vue Router, Axios 等) 和 npm 脚本 (`dev`, `build`)。

*   **`src/` (源代码)**
    *   `main.js`: 前端入口文件，挂载 Vue 应用，引入路由和样式。
    *   `App.vue`: 根组件。
    *   `style.css`: 全局样式文件。

*   **`src/router/`**
    *   `index.js`: 路由定义文件。
        *   定义了 `/` (Home), `/products` (List), `/login` 等路由。
        *   包含**路由守卫**：检查 `requiresAuth` 和 `requiresAdmin` 权限。

*   **`src/services/`**
    *   `api.js`: Axios 封装，统一处理 API 请求基础路径和拦截器。

*   **`src/views/` (页面视图)**
    *   `Home.vue`: 首页。
    *   `ProductList.vue`: 商品列表页。
    *   `ProductDetail.vue`: 商品详情页。
    *   `Login.vue` / `Register.vue`: 认证页面。
    *   `Orders.vue`: 用户订单列表。
    *   `Favorites.vue`: 收藏夹。
    *   `admin/AdminDashboard.vue`: 管理员后台仪表盘。

*   **`src/components/` (公共组件)**
    *   `Header.vue`: 顶部导航栏。
    *   `Footer.vue`: 底部页脚。

---

## 4. 忽略文件说明 (.gitignore)

项目配置了 `.gitignore` 以排除不必要的文件：

*   **依赖库**：`node_modules/` (前端), `venv/` 或 `__pycache__/` (后端)。
*   **构建产物**：`dist/` (前端构建输出)。
*   **系统文件**：`.DS_Store`, `.idea/`, `.vscode/` (IDE 配置)。
*   **日志文件**：`*.log`。
*   **敏感配置**：`.env` (通常建议忽略，需确认)。

---

## 5. 开发注意事项

1.  **环境配置**：
    *   后端需配置 PostgreSQL 数据库连接字符串。
    *   前端需确保 API 地址配置正确 (通常在 `vite.config.js` 或 `.env` 中)。

2.  **权限控制**：
    *   前端路由守卫仅做 UI 层面的拦截。
    *   后端 API 必须校验 JWT Token (`@jwt_required`) 以确保安全。

3.  **数据库迁移**：
    *   使用 `create_db.py` 或 Flask-Migrate 进行数据库结构的变更管理。
