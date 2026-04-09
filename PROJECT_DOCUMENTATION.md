# 咖啡机商城项目文档

## 📋 项目概述

咖啡机商城是一个完整的电子商务平台，专注于咖啡机及相关产品的在线销售。该项目采用前后端分离架构，提供了完整的商城功能和强大的后台管理系统。

**项目名称：** Coffee Machine Store  
**版本：** 1.0.0  
**开发状态：** 开发中  
**部署方式：** Docker 容器化部署（推荐）/ 本地分离部署

---

## 🏗️ 技术架构

### 后端技术栈

| 技术 | 版本 | 用途 |
|------|------|------|
| **Flask** | 2.3.3 | Web 框架核心 |
| **Flask-SQLAlchemy** | 3.0.5 | ORM 数据库操作 |
| **Flask-JWT-Extended** | 4.5.2 | JWT 身份认证 |
| **Flask-CORS** | 4.0.0 | 跨域资源共享 |
| **Flask-Migrate** | 4.0.5 | 数据库迁移管理 |
| **PostgreSQL** | - | 关系型数据库 |
| **psycopg2-binary** | 2.9.11 | PostgreSQL 适配器 |
| **bcrypt** | 4.0.1 | 密码加密 |
| **python-dotenv** | 1.0.0 | 环境变量管理 |
| **marshmallow** | 3.20.1 | 数据序列化 |

### 前端技术栈

| 技术 | 版本 | 用途 |
|------|------|------|
| **Vue.js** | 3.4.0 | 前端框架 |
| **Vue Router** | 4.3.0 | 路由管理 |
| **Vite** | 5.0.0 | 构建工具 |
| **Axios** | 1.6.0 | HTTP 客户端 |
| **Tailwind CSS** | 3.4.0 | CSS 框架 |
| **Sortable.js** | 1.15.6 | 拖拽排序 |
| **WangEditor** | 5.1.23 | 富文本编辑器 |
| **Vitest** | 4.0.16 | 单元测试框架 |

### 数据库

- **类型：** PostgreSQL
- **连接地址：** 192.168.6.58:5438
- **数据库名：** kg-db

---

## 🎯 核心功能模块

### 1. 用户模块 (User)

#### 前台功能
- ✅ 用户注册（邮箱验证码验证）
- ✅ 用户登录（JWT Token 认证）
- ✅ 个人资料管理
- ✅ 密码修改
- ✅ 收货地址管理
- ✅ 订单历史查询

#### 后台功能
- ✅ 用户列表管理
- ✅ 用户权限管理
- ✅ 管理员权限控制

### 2. 商品模块 (Product)

#### 前台功能
- ✅ 商品列表展示（分页、搜索、排序）
- ✅ 商品详情查看
- ✅ 商品分类筛选
- ✅ 商品收藏功能
- ✅ 商品评价查看

#### 后台功能
- ✅ 商品 CRUD 操作
- ✅ 商品库存管理
- ✅ 商品图片上传
- ✅ 商品分类管理
- ✅ 推荐商品管理

### 3. 订单模块 (Order)

#### 前台功能
- ✅ 购物车管理
- ✅ 订单创建
- ✅ 订单支付
- ✅ 订单追踪
- ✅ 订单详情查看

#### 后台功能
- ✅ 订单列表管理
- ✅ 订单状态更新
- ✅ 订单统计分析
- ✅ 订单导出功能

### 4. 评价模块 (Review)

- ✅ 商品评价发布
- ✅ 评价点赞功能
- ✅ 评价审核管理
- ✅ 评价回复功能
- ✅ 评价数据统计

### 5. 内容管理模块

#### 广告管理 (Ad)
- ✅ 轮播广告管理
- ✅ 广告位排序
- ✅ 广告时间控制
- ✅ 广告状态管理

#### 菜单管理 (Menu)
- ✅ 导航菜单管理
- ✅ 二级菜单支持
- ✅ 拖拽排序功能
- ✅ 菜单图标配置

#### 快捷链接 (QuickLink)
- ✅ 快捷链接管理
- ✅ 点击统计
- ✅ 权限控制
- ✅ 从自定义页面选择链接

#### 自定义页面 (Page)
- ✅ 富文本页面编辑
- ✅ 页面 SEO 配置
- ✅ 页面状态管理
- ✅ 页面预览功能

### 6. 系统设置模块 (System)

#### 网站配置
- ✅ 基本信息设置（站点名称、描述、关键词）
- ✅ SEO 配置
- ✅ Logo 和 Favicon 设置
- ✅ 版权和备案信息
- ✅ **联系我们信息配置**（电话、邮箱、地址、营业时间）

#### 邮件配置
- ✅ SMTP 服务器设置
- ✅ 邮件模板管理
- ✅ 测试邮件发送

#### 主题配置
- ✅ 颜色主题管理
- ✅ 主题版本控制
- ✅ 主题预览功能
- ✅ 深色模式支持

### 7. 数据统计模块

- ✅ 销售额统计
- ✅ 订单统计
- ✅ 用户增长统计
- ✅ 商品销量排行
- ✅ 实时数据展示

---

## 📁 项目文件结构

### 后端目录结构

```
backend/
├── app/
│   └── __init__.py              # Flask 应用工厂
├── controllers/                  # 控制器层（业务逻辑）
│   ├── ad_controller.py         # 广告管理
│   ├── cart_controller.py       # 购物车管理
│   ├── category_controller.py   # 分类管理
│   ├── favorite_controller.py   # 收藏管理
│   ├── featured_controller.py   # 推荐商品管理
│   ├── menu_controller.py       # 菜单管理
│   ├── order_controller.py      # 订单管理
│   ├── page_controller.py       # 自定义页面管理
│   ├── product_controller.py    # 商品管理
│   ├── quick_link_controller.py # 快捷链接管理
│   ├── review_controller.py     # 评价管理
│   ├── section_controller.py    # 版块管理
│   ├── system_controller.py     # 系统设置
│   ├── theme_controller.py      # 主题管理
│   ├── upload_controller.py     # 文件上传
│   └── user_controller.py       # 用户管理
├── models/                       # 数据模型层
│   ├── ad.py                    # 广告模型
│   ├── cart.py                  # 购物车模型
│   ├── category.py              # 分类模型
│   ├── email_template.py        # 邮件模板模型
│   ├── email_verification.py    # 邮箱验证模型
│   ├── favorite.py              # 收藏模型
│   ├── featured_product.py      # 推荐商品模型
│   ├── menu.py                  # 菜单模型
│   ├── operation_log.py         # 操作日志模型
│   ├── order.py                 # 订单模型
│   ├── page.py                  # 自定义页面模型
│   ├── product.py               # 商品模型
│   ├── quick_link.py            # 快捷链接模型
│   ├── review.py                # 评价模型
│   ├── section.py               # 版块模型
│   ├── system_config.py         # 系统配置模型
│   ├── theme.py                 # 主题模型
│   ├── theme_version.py         # 主题版本模型
│   └── user.py                  # 用户模型
├── utils/                        # 工具类
│   ├── crypto.py                # 加密工具
│   └── email_sender.py          # 邮件发送工具
├── config/                       # 配置文件
│   ├── init_db.py               # 数据库初始化
│   ├── schema.sql               # 数据库架构
│   └── ...                      # 其他初始化脚本
├── tests/                        # 单元测试
│   ├── conftest.py              # 测试配置
│   ├── test_email_flow.py       # 邮件测试
│   ├── test_profile_flow.py     # 用户资料测试
│   └── test_theme_flow.py       # 主题测试
├── uploads/                      # 上传文件目录
├── .env                         # 环境变量配置
├── requirements.txt             # Python 依赖
└── run.py                       # 应用启动文件
```

### 前端目录结构

```
frontend/
├── src/
│   ├── assets/                  # 静态资源
│   │   └── css/
│   │       ├── admin-styles.css
│   │       └── color-variables.css
│   ├── components/              # 通用组件
│   │   ├── admin/
│   │   │   ├── AdminSidebar.vue     # 后台侧边栏
│   │   │   ├── ConfirmModal.vue     # 确认对话框
│   │   │   └── GlobalMessage.vue    # 全局消息提示
│   │   ├── AdCarousel.vue           # 广告轮播
│   │   ├── Footer.vue               # 页脚（含动态联系信息）
│   │   ├── Header.vue               # 页头
│   │   └── Pagination.vue           # 分页组件
│   ├── composables/             # Vue 组合式函数
│   │   ├── useConfirm.js
│   │   ├── useMessage.js
│   │   └── useTheme.js
│   ├── router/                  # 路由配置
│   │   └── index.js
│   ├── services/                # API 服务
│   │   └── api.js               # 所有 API 接口定义
│   ├── store/                   # 状态管理
│   │   ├── quickLinkStore.js    # 快捷链接状态
│   │   └── siteConfig.js        # 网站配置状态
│   ├── utils/                   # 工具函数
│   │   └── adminHelpers.js      # 后台辅助函数
│   ├── views/                   # 页面视图
│   │   ├── admin/               # 后台管理页面
│   │   │   ├── modules/
│   │   │   │   ├── AdManagement.vue          # 广告管理
│   │   │   │   ├── BasicSettings.vue         # 基本设置（含联系信息）
│   │   │   │   ├── CartManagement.vue        # 购物车管理
│   │   │   │   ├── CategoryManagement.vue    # 分类管理
│   │   │   │   ├── DashboardStats.vue        # 数据统计
│   │   │   │   ├── EmailSettings.vue         # 邮件设置
│   │   │   │   ├── FeaturedManagement.vue    # 推荐商品管理
│   │   │   │   ├── MenuManagement.vue        # 菜单管理
│   │   │   │   ├── OrderManagement.vue       # 订单管理
│   │   │   │   ├── PageManagement.vue        # 页面管理
│   │   │   │   ├── ProductManagement.vue     # 商品管理
│   │   │   │   ├── QuickLinkManagement.vue   # 快捷链接管理
│   │   │   │   ├── ReviewManagement.vue      # 评价管理
│   │   │   │   └── UserManagement.vue        # 用户管理
│   │   │   ├── AdminDashboard.vue            # 后台主页
│   │   │   └── StyleManagement.vue           # 风格管理
│   │   ├── Cart.vue                  # 购物车页面
│   │   ├── Favorites.vue             # 收藏页面
│   │   ├── Home.vue                  # 首页
│   │   ├── Login.vue                 # 登录页面
│   │   ├── Orders.vue                # 订单页面
│   │   ├── PageView.vue              # 自定义页面视图
│   │   ├── ProductDetail.vue         # 商品详情
│   │   ├── ProductList.vue           # 商品列表
│   │   ├── Profile.vue               # 个人资料
│   │   ├── Purchase.vue              # 结算页面
│   │   └── Register.vue              # 注册页面
│   ├── App.vue                  # 根组件
│   ├── main.js                  # 入口文件
│   └── style.css                # 全局样式
├── public/                      # 公共静态文件
├── dist/                        # 构建输出目录
├── tests/                       # 测试文件
│   └── unit/
│       └── quickLinkStore.spec.js
├── .gitignore
├── index.html
├── package.json                 # Node.js 依赖
├── vite.config.js              # Vite 配置
├── tailwind.config.js          # Tailwind CSS 配置
└── postcss.config.js           # PostCSS 配置
```

---

## 🗄️ 数据库模型

### 核心数据表

| 表名 | 说明 | 关键字段 |
|------|------|---------|
| **users** | 用户表 | id, username, email, password_hash, is_admin |
| **products** | 商品表 | id, name, price, stock, category_id, description |
| **orders** | 订单表 | id, user_id, total_amount, status, created_at |
| **order_items** | 订单项表 | id, order_id, product_id, quantity, price |
| **categories** | 分类表 | id, name, parent_id, sort_order |
| **reviews** | 评价表 | id, user_id, product_id, rating, content |
| **carts** | 购物车表 | id, user_id, product_id, quantity |
| **favorites** | 收藏表 | id, user_id, product_id |
| **menus** | 菜单表 | id, title, url, parent_id, sort_order |
| **ads** | 广告表 | id, title, image_url, link_url, sort_order |
| **quick_links** | 快捷链接表 | id, title, url, icon, click_count |
| **pages** | 自定义页面表 | id, title, slug, content, is_active |
| **system_configs** | 系统配置表 | id, key, value, is_encrypted |
| **email_templates** | 邮件模板表 | id, template_key, subject, body_html |
| **themes** | 主题表 | id, name, config, is_active |
| **featured_products** | 推荐商品表 | id, product_id, sort_order |

---

## 🔌 API 接口说明

### 基础路径
- **后端 API：** `http://localhost:5000/api`
- **前端服务：** `http://localhost:3003`

### 主要接口分类

#### 1. 用户接口 (`/api/users`)
```
POST   /register              # 用户注册
POST   /login                 # 用户登录
GET    /profile               # 获取个人信息
PUT    /profile               # 更新个人信息
POST   /send-verification-code # 发送验证码
GET    /admin/users           # 获取用户列表（管理员）
```

#### 2. 商品接口 (`/api/products`)
```
GET    /                      # 获取商品列表
GET    /:id                   # 获取商品详情
POST   /                      # 创建商品（管理员）
PUT    /:id                   # 更新商品（管理员）
DELETE /:id                   # 删除商品（管理员）
GET    /new-arrivals          # 获取新品
```

#### 3. 订单接口 (`/api/orders`)
```
GET    /                      # 获取订单列表
GET    /:id                   # 获取订单详情
POST   /                      # 创建订单
PUT    /:id/status            # 更新订单状态
```

#### 4. 购物车接口 (`/api/cart`)
```
GET    /                      # 获取购物车
POST   /items                 # 添加商品到购物车
PUT    /items/:id             # 更新购物车项
DELETE /items/:id             # 删除购物车项
DELETE /clear                 # 清空购物车
```

#### 5. 菜单接口 (`/api/menus`)
```
GET    /public                # 获取公开菜单
GET    /                      # 获取所有菜单（管理员）
POST   /                      # 创建菜单（管理员）
PUT    /:id                   # 更新菜单（管理员）
DELETE /:id                   # 删除菜单（管理员）
POST   /reorder               # 批量更新菜单排序（管理员）
```

#### 6. 系统配置接口 (`/api/system`)
```
GET    /website-config        # 获取网站配置（管理员）
PUT    /website-config        # 更新网站配置（管理员）
GET    /public-config         # 获取公开配置
GET    /email-config          # 获取邮件配置（管理员）
PUT    /email-config          # 更新邮件配置（管理员）
POST   /email-test            # 发送测试邮件（管理员）
```

---

## 🚀 部署说明

### 环境要求

- **Python：** 3.8+
- **Node.js：** 16+
- **PostgreSQL：** 12+
- **Docker：** 20.10+（可选，用于容器化部署）
- **操作系统：** Windows / Linux / macOS

---

## 🐳 Docker 容器化部署（推荐）

### 部署架构

本项目提供了基于 Docker 的容器化部署方案，具有以下特点：

- **前后端合并容器**：前端（Vue3）和后端（Flask）合并在一个容器中
  - 前端：使用 Vite 构建为静态文件，由 Flask 提供服务
  - 后端：Flask API 服务运行在 3003 端口
  - 对外暴露：仅 3003 端口

- **独立数据库容器**：PostgreSQL 15
  - 仅在 Docker 内部网络中可访问
  - 自动执行初始化 SQL 脚本
  - 数据持久化到 Docker volume

### 快速启动

#### 1. 构建并启动所有服务

```bash
# 在项目根目录执行
docker-compose up -d --build
```

#### 2. 查看日志

```bash
# 查看所有服务日志
docker-compose logs -f

# 只查看应用日志
docker-compose logs -f app

# 只查看数据库日志
docker-compose logs -f db
```

#### 3. 访问应用

打开浏览器访问：`http://localhost:3003`

### Docker 常用命令

#### 服务管理
```bash
# 停止服务
docker-compose down

# 停止并删除数据卷
docker-compose down -v

# 重新构建应用
docker-compose up -d --build app

# 查看运行状态
docker-compose ps
```

#### 容器调试
```bash
# 进入应用容器
docker exec -it coffee-machine-app bash

# 进入数据库容器
docker exec -it coffee-machine-db psql -U admin -d coffee_machine_db
```

#### 数据库操作
```bash
# 连接数据库
docker exec -it coffee-machine-db psql -U admin -d coffee_machine_db

# 查看所有表
\dt

# 查询示例
SELECT * FROM users;
```

### 数据初始化流程

应用容器启动时会自动执行以下步骤：

1. **等待数据库就绪**：使用健康检查确保数据库可用
2. **创建数据表**：使用 Flask-SQLAlchemy 的 `db.create_all()` 创建所有表
3. **导入初始数据**：执行 `seed_all_data.py` 导入以下数据：
   - 菜单项
   - 快速链接
   - 页面内容
   - 首页版块
   - 系统配置
   - 主题配置
   - 邮件模板

### 环境变量配置

在 `docker-compose.yml` 中可以修改以下环境变量：

#### 数据库配置
```yaml
DB_HOST: db                    # 数据库主机
DB_PORT: 5432                  # 数据库端口
DB_NAME: coffee_machine_db     # 数据库名称
DB_USER: admin                 # 数据库用户
DB_PASSWORD: admin123          # 数据库密码（生产环境请修改）
```

#### 应用配置
```yaml
PORT: 3003                     # 应用端口
DEBUG: "False"                 # 调试模式
SECRET_KEY: "your-secret-key"  # Flask 密钥（生产环境请修改）
JWT_SECRET_KEY: "jwt-key"      # JWT 密钥（生产环境请修改）
```

### 数据持久化

- **数据库数据**：存储在 Docker volume `postgres_data` 中
- **上传文件**：通过 volume 挂载到 `./backend/uploads` 目录

### 生产环境部署建议

1. **修改密钥**：在 `docker-compose.yml` 中修改 `SECRET_KEY` 和 `JWT_SECRET_KEY`
2. **修改数据库密码**：修改 `POSTGRES_PASSWORD` 和 `DB_PASSWORD`
3. **配置域名**：修改 CORS 设置以允许你的域名访问
4. **使用反向代理**：建议在前面加一层 Nginx 或 Traefik
5. **备份数据**：定期备份 `postgres_data` volume
   ```bash
   # 备份数据库
   docker exec coffee-machine-db pg_dump -U admin coffee_machine_db > backup.sql
   
   # 恢复数据库
   docker exec -i coffee-machine-db psql -U admin coffee_machine_db < backup.sql
   ```
6. **监控日志**：配置日志收集和监控系统

### Docker 文件说明

- **`Dockerfile`**：前后端合并的多阶段构建文件
- **`docker-compose.yml`**：服务编排配置文件
- **`docker-entrypoint.sh`**：应用容器启动脚本
- **`init-db.sql`**：数据库初始化脚本
- **`.dockerignore`**：Docker 构建优化配置

### 故障排查

#### 应用无法连接数据库
```bash
# 检查数据库是否就绪
docker-compose ps

# 查看数据库日志
docker-compose logs db
```

#### 重置数据库
```bash
# 停止并删除所有容器和数据卷
docker-compose down -v

# 重新启动
docker-compose up -d --build
```

#### 前端资源 404
```bash
# 检查静态文件是否正确构建
docker exec -it coffee-machine-app ls -la /app/static
```

---

## 💻 本地开发部署

### 后端部署步骤

```bash
# 1. 进入后端目录
cd backend

# 2. 创建虚拟环境
python -m venv venv

# 3. 激活虚拟环境
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate

# 4. 安装依赖
pip install -r requirements.txt

# 5. 配置环境变量
# 编辑 .env 文件，配置数据库连接等信息

# 6. 初始化数据库
python config/init_db.py

# 7. 运行数据初始化脚本（可选）
python seed_all_data.py

# 8. 启动应用
python run.py
```

### 前端部署步骤

```bash
# 1. 进入前端目录
cd frontend

# 2. 安装依赖
npm install

# 3. 开发环境运行
npm run dev

# 4. 生产环境构建
npm run build

# 5. 预览构建结果
npm run preview
```

### 配置说明

#### 后端配置 (`.env`)
```env
SECRET_KEY=your-secret-key-1234567890
DATABASE_URL=postgresql://user:password@host:port/database
JWT_SECRET_KEY=jwt-secret-key-0987654321
JWT_ACCESS_TOKEN_EXPIRES=3600
DEBUG=True
PORT=5000
```

#### 前端配置 (`vite.config.js`)
```javascript
server: {
  port: 3003,
  proxy: {
    '/api': {
      target: 'http://localhost:5000',
      changeOrigin: true
    }
  }
}
```

---

## 🔐 权限控制

### 角色定义
- **普通用户：** 浏览商品、下单、评价、管理个人信息
- **管理员：** 所有后台管理功能，包括商品、订单、用户、系统配置等

### 认证机制
- 使用 **JWT Token** 进行身份认证
- Token 有效期：1 小时
- 需要登录的接口在请求头中携带：`Authorization: Bearer <token>`

---

## 🎨 特色功能

### 1. 菜单管理高级功能
- ✅ 拖拽排序（使用 Sortable.js）
- ✅ 二级菜单支持
- ✅ 树形结构展示
- ✅ 从自定义页面选择链接

### 2. 主题系统
- ✅ 颜色配置管理
- ✅ 主题版本控制
- ✅ 深色模式支持
- ✅ 实时主题预览

### 3. 动态联系信息
- ✅ 后台统一配置
- ✅ 前端自动读取显示
- ✅ 包含电话、邮箱、地址、营业时间等

### 4. 富文本编辑
- ✅ WangEditor 集成
- ✅ 图片上传支持
- ✅ 页面预览功能

### 5. 数据统计
- ✅ 实时销售数据
- ✅ 订单统计图表
- ✅ 用户增长趋势
- ✅ 商品销量排行

---

## 📊 性能优化

### 前端优化
- ✅ 路由懒加载
- ✅ 图片懒加载
- ✅ 组件按需引入
- ✅ 生产环境代码压缩

### 后端优化
- ✅ 数据库查询优化
- ✅ 分页查询支持
- ✅ 缓存机制（待实现）
- ✅ API 响应压缩

---

## 🧪 测试

### 后端测试
```bash
cd backend
pytest tests/
```

### 前端测试
```bash
cd frontend
npm run test
```

### 测试覆盖
- ✅ 用户注册登录流程
- ✅ 邮件发送功能
- ✅ 主题配置功能
- ✅ 个人资料更新
- ✅ 快捷链接状态管理

---

## 📝 开发规范

### 代码规范
- **Python：** PEP 8
- **JavaScript/Vue：** ESLint + Vue Style Guide
- **CSS：** Tailwind CSS Utilities

### Git 提交规范
```
feat: 新增功能
fix: 修复问题
docs: 文档更新
style: 代码格式调整
refactor: 代码重构
test: 测试相关
chore: 构建/工具相关
```

### 命名规范
- **文件名：** 小写下划线（Python）/ 驼峰命名（Vue）
- **变量名：** 小写下划线（Python）/ 驼峰命名（JavaScript）
- **类名：** 大驼峰命名
- **常量：** 全大写下划线

---

## 🔧 常用工具脚本

### 数据库相关
```bash
# 初始化数据库
python backend/config/init_db.py

# 重置管理员密码
python backend/reset_admin_pwd.py

# 检查数据库状态
python backend/check_all_tables.py

# 初始化联系信息配置
python backend/init_contact_config.py
```

### 数据填充
```bash
# 填充所有测试数据
python backend/seed_all_data.py

# 填充特定模块数据
python backend/init_menu_db.py
python backend/init_ad_db.py
python backend/init_quick_links_db.py
```

### API 测试
```bash
# 测试所有 API
python backend/test_all_apis.py

# 测试特定模块
python backend/test_contact_config.py
python backend/test_menu_features.py
```

---

## 🐛 常见问题

### 1. CORS 跨域问题
**问题：** 前端无法访问后端 API  
**解决：** 检查后端 CORS 配置，确保前端端口在白名单中

### 2. 数据库连接失败
**问题：** 无法连接到 PostgreSQL 数据库  
**解决：** 检查 `.env` 文件中的数据库配置，确保数据库服务正在运行

### 3. JWT Token 过期
**问题：** 登录后一段时间接口返回 401  
**解决：** Token 默认 1 小时过期，需要重新登录或实现刷新 Token 机制

### 4. 图片上传失败
**问题：** 上传图片后显示不出来  
**解决：** 检查 `uploads/` 目录权限，确保静态文件服务正常

---

## 📞 联系方式

### 默认管理员账号
- **用户名：** admin
- **邮箱：** admin@example.com
- **密码：** admin（首次部署后请修改）

### 技术支持
- 项目仓库：待添加
- 问题反馈：待添加
- 开发文档：见各模块 README

---

## 📅 更新日志

### v1.0.0 (2024-12-24)
- ✅ 完成核心商城功能
- ✅ 完成后台管理系统
- ✅ 实现菜单拖拽排序
- ✅ 添加动态联系信息配置
- ✅ 完成主题系统
- ✅ 实现自定义页面管理
- ✅ 添加邮件发送功能
- ✅ 实现 Docker 容器化部署（前后端合并）
- ✅ 数据库自动初始化和种子数据导入

---

## 📜 许可证

本项目为私有项目，版权所有。未经授权不得用于商业用途。

---

## 🙏 致谢

感谢所有开源项目的贡献者，特别是：
- Flask 社区
- Vue.js 团队
- Tailwind CSS 团队
- 所有依赖包的维护者

---

**最后更新时间：** 2024-12-24  
**文档版本：** 1.0  
**维护者：** 项目开发团队
