# GitHub 仓库配置指南

## 仓库信息
- 仓库名称：`ai-construction-cost-management-system`
- 描述：造价咨询企业AI业务管理系统 - 基于智能体的完整解决方案

## 推送步骤

### 1. 创建GitHub仓库
```bash
# 在GitHub上创建新仓库
# 仓库名：ai-construction-cost-management-system
# 描述：造价咨询企业AI业务管理系统
# 设为公开或私有（根据需要）
```

### 2. 添加远程仓库
```bash
git remote add origin https://github.com/YOUR_USERNAME/ai-construction-cost-management-system.git
```

### 3. 推送代码
```bash
git push -u origin main
```

## 分支管理策略

### 主分支 (main)
- 稳定版本代码
- 通过测试和审核的代码
- 可直接部署到生产环境

### 开发分支 (dev)
- 日常开发分支
- 合并所有功能分支
- 定期合并到main分支

### 功能分支 (feature/*)
- 每个智能体模块一个分支
- 命名规范：`feature/quota-standards-agent`
- 开发完成后合并到dev分支

## 标签管理
- 版本标签：`v1.0.0`, `v1.1.0` 等
- 发布时创建标签：`git tag -a v1.0.0 -m "Release version 1.0.0"`

## 工作流程

### 开发新智能体
```bash
# 创建功能分支
git checkout -b feature/new-agent-name

# 开发代码...
# 提交更改
git add .
git commit -m "feat: 实现新智能体功能"

# 推送分支
git push origin feature/new-agent-name

# 创建Pull Request合并到dev分支
```

### 发布新版本
```bash
# 合并dev到main
git checkout main
git merge dev

# 创建版本标签
git tag -a v1.1.0 -m "Release version 1.1.0"

# 推送标签
git push origin v1.1.0
```

## CI/CD 配置
建议配置GitHub Actions实现自动化：
- 代码检查 (linting)
- 单元测试
- 自动部署到Dify
- 文档自动更新

## 协作规范
- 提交信息格式：`type: description`
- 类型包括：`feat`, `fix`, `docs`, `style`, `refactor`, `test`, `chore`
- 每个提交应有清晰的描述
- 大功能建议分多次提交

## 安全注意事项
- 不要提交敏感信息（如API密钥）
- 使用 `.gitignore` 排除临时文件
- 定期审查代码权限