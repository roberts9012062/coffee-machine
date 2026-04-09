# 风格管理 (Theme Management) API 文档

本文档介绍了风格管理模块的 RESTful API 接口。

## 基础路径
`GET/POST/PUT/DELETE /api/themes`

## 接口列表

### 1. 获取所有风格列表
- **路径**: `GET /api/themes/`
- **说明**: 返回所有已创建的主题列表。
- **认证**: 不需要

### 2. 获取当前启用的风格
- **路径**: `GET /api/themes/active`
- **说明**: 返回当前正在应用的主题配置。
- **认证**: 不需要

### 3. 创建新风格
- **路径**: `POST /api/themes/`
- **认证**: 需要 (JWT)
- **请求体 (JSON)**:
  ```json
  {
    "name": "主题名称",
    "description": "描述文本",
    "version": "1.0.0",
    "scope": "global",
    "variables": {
      "--color-primary-main": "#2563eb",
      ...
    }
  }
  ```

### 4. 更新风格
- **路径**: `PUT /api/themes/<id>`
- **认证**: 需要 (JWT)
- **说明**: 修改指定 ID 的主题配置。

### 5. 删除风格
- **路径**: `DELETE /api/themes/<id>`
- **认证**: 需要 (JWT)
- **说明**: 删除指定主题。注意：当前启用的主题无法删除。

### 6. 应用/激活风格
- **路径**: `POST /api/themes/<id>/activate`
- **认证**: 需要 (JWT)
- **说明**: 将指定主题设置为全局活动主题。

### 7. 导出风格
- **路径**: `GET /api/themes/export/<id>`
- **认证**: 需要 (JWT)
- **说明**: 下载主题配置的 JSON 文件。

### 8. 导入风格
- **路径**: `POST /api/themes/import`
- **认证**: 需要 (JWT)
- **请求体**: `multipart/form-data` (包含文件字段 `file`)
- **说明**: 上传 JSON 文件以创建新主题。

## 风格应用范围 (Scope) 说明
- `global`: 全站生效（默认）
- `admin`: 仅在后台管理页面生效
- `frontend`: 仅在前端展示页面生效

## 核心 CSS 变量说明
系统主要通过以下 CSS 变量控制视觉风格：
- `--color-primary-main`: 品牌主色
- `--color-text-title`: 标题文字颜色
- `--color-bg-body`: 页面背景色
- `--color-border-light`: 边框颜色
... (完整列表详见管理界面编辑器)
