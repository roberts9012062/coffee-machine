# 咖啡机商城 - 全栈电商平台

一个基于 Flask + Vue.js 的全栈电商项目，专注于咖啡机销售平台。

## 项目结构

```
APP/
├── backend/          # 后端 Flask 应用
│   ├── app/          # Flask 应用核心
│   ├── config/       # 配置文件
│   ├── controllers/  # 控制器
│   ├── models/       # 数据模型
│   ├── tests/        # 测试文件
│   └── utils/        # 工具函数
├── frontend/         # 前端 Vue.js 应用
│   ├── src/          # 源代码
│   ├── public/       # 静态资源
│   ├── dist/         # 构建输出
│   └── tests/        # 前端测试
├── docker-compose.yml # Docker 配置
└── Dockerfile       # Docker 镜像配置
```

## 功能特性

- **用户管理**: 注册、登录、个人信息管理
- **商品管理**: 商品展示、分类、搜索
- **购物功能**: 购物车、收藏、下单
- **评价系统**: 商品评价、点赞
- **后台管理**: 商品、订单、用户管理
- **内容管理**: 广告、推荐、页面管理
- **主题定制**: 样式主题管理
- **菜单系统**: 动态菜单配置

## 技术栈

- **后端**: Python Flask, PostgreSQL, SQLAlchemy
- **前端**: Vue.js 3, Vite, Tailwind CSS
- **数据库**: PostgreSQL
- **部署**: Docker, Docker Compose

## 安装与运行

### 环境要求

- Python 3.8+
- Node.js 16+
- PostgreSQL
- Docker (可选)

### 安全配置

> ⚠️ **重要安全提醒**：
> 
> 项目中的数据库连接信息已从代码中移除。首次运行前需要配置数据库连接：
> 
> 1. 复制 `backend/config/db_config_example.py` 为 `backend/config/db_config.py`
> 2. 修改 `db_config.py` 中的数据库连接参数
> 3. 或者设置相应的环境变量

### 本地开发

#### 后端设置

```bash
cd backend
pip install -r requirements.txt

# 配置数据库连接
cp config/db_config_example.py config/db_config.py
# 编辑 config/db_config.py 文件，填入实际的数据库连接信息

python create_db.py  # 创建数据库
python config/init_db.py  # 初始化表结构
python run.py  # 启动后端服务
```

#### 前端设置

```bash
cd frontend
npm install
npm run dev  # 启动前端开发服务器
```

### Docker 部署

```bash
docker-compose up -d  # 启动所有服务
```

## API 接口

后端 API 服务默认运行在 `http://localhost:5000`

## 贡献

欢迎提交 Issue 和 Pull Request 来改进项目。

## 许可证

[MIT License](LICENSE)