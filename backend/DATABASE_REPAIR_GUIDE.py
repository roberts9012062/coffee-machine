"""
数据库修复和维护工具使用说明
========================================

本项目提供了一套完整的数据库修复和维护工具，用于检查、修复和验证数据库状态。

## 修复工具列表

### 1. check_all_tables.py - 数据库表检查工具
**用途**: 检查数据库中所有表的存在状态
**使用**: python check_all_tables.py
**输出**: 显示所有表的存在状态，标记缺失的表

### 2. fix_database.py - 数据库修复工具
**用途**: 自动创建所有缺失的数据库表
**使用**: python fix_database.py
**功能**: 
  - 自动检测缺失的表
  - 根据模型定义创建表结构
  - 验证修复结果

### 3. seed_all_data.py - 种子数据初始化工具
**用途**: 为新创建的表添加初始数据
**使用**: python seed_all_data.py
**初始化内容**:
  - 6个菜单项
  - 4个快速链接
  - 4个自定义页面
  - 3个首页版块
  - 8个系统配置项
  - 1个默认主题
  - 3个邮件模板

### 4. test_all_apis.py - API功能验证工具
**用途**: 测试所有API端点是否正常工作
**使用**: python test_all_apis.py
**测试范围**:
  - 健康检查
  - 菜单API
  - 快速链接API
  - 版块API
  - 系统配置API
  - 主题API
  - 分类API
  - 产品API
  - 页面API
  - 广告API
  - 推荐产品API

### 5. generate_repair_report.py - 修复报告生成工具
**用途**: 生成完整的数据库状态和修复报告
**使用**: python generate_repair_report.py
**报告内容**:
  - 数据库表结构验证
  - 数据完整性验证
  - API控制器验证
  - 功能模块状态
  - 修复总结

## 完整修复流程

如果数据库出现问题，按以下步骤执行修复：

1. **检查问题**
   ```bash
   python check_all_tables.py
   ```
   这会显示哪些表缺失或存在问题

2. **修复数据库**
   ```bash
   python fix_database.py
   ```
   自动创建所有缺失的表

3. **初始化数据**
   ```bash
   python seed_all_data.py
   ```
   为新表添加必要的初始数据

4. **验证API**
   ```bash
   python test_all_apis.py
   ```
   确保所有API端点正常工作

5. **生成报告**
   ```bash
   python generate_repair_report.py
   ```
   查看完整的修复状态报告

## 数据库表清单

项目包含以下23个数据库表：

### 核心表
- users - 用户表
- products - 产品表
- categories - 分类表
- orders - 订单表
- order_items - 订单项表

### 交互功能表
- reviews - 评论表
- review_likes - 评论点赞表
- favorites - 收藏表
- carts - 购物车表
- cart_items - 购物车项表

### 界面配置表
- menus - 菜单表
- ads - 广告表
- featured_products - 推荐产品表
- sections - 版块表
- section_items - 版块项表
- quick_links - 快速链接表
- pages - 自定义页面表

### 系统配置表
- system_configs - 系统配置表
- themes - 主题表
- theme_versions - 主题版本表
- email_templates - 邮件模板表
- email_verifications - 邮件验证表
- operation_logs - 操作日志表

## 常见问题

### Q1: 修复后某些功能仍然不可用？
A: 确保已执行seed_all_data.py初始化必要数据，某些功能需要配置数据才能正常工作。

### Q2: API测试失败怎么办？
A: 
1. 确保Flask服务器正在运行
2. 检查端口5000是否被占用
3. 查看服务器日志中的错误信息

### Q3: 如何添加管理员账号？
A: 使用reset_admin_pwd.py或reset_admin_password.py脚本

### Q4: 数据库连接失败？
A: 检查.env文件中的DATABASE_URL配置是否正确

## 维护建议

1. **定期备份**: 在执行任何修复操作前，建议先备份数据库
2. **版本控制**: 保留好所有模型定义文件
3. **日志记录**: 定期查看operation_logs表了解系统操作历史
4. **性能监控**: 使用monitor_db.py监控数据库性能

## 修复历史记录

### 2025-12-23 修复记录
- ✅ 补全了15个缺失的数据库表
  - carts, cart_items
  - menus
  - ads
  - featured_products
  - sections, section_items
  - system_configs
  - quick_links
  - pages
  - themes, theme_versions
  - email_templates, email_verifications
  - operation_logs

- ✅ 初始化了所有必要的种子数据
- ✅ 修复了featured_controller的公共端点
- ✅ 所有API测试通过(11/11)
- ✅ 所有功能模块恢复正常

## 联系与支持

如遇到问题，请检查：
1. 数据库连接是否正常
2. 所有依赖包是否安装
3. Python版本是否为3.10+
4. PostgreSQL版本是否兼容
"""

if __name__ == '__main__':
    print(__doc__)
