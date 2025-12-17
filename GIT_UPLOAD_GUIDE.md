# 📤 GitHub 上传指南

本指南将帮助您将物流 AI 代理系统上传到 GitHub。

## 📋 准备工作检查清单

在上传前，请确认：

- ✅ `.env` 文件已被 `.gitignore` 排除（包含敏感的 API Key）
- ✅ 日志文件已清理
- ✅ 临时测试文件已删除
- ✅ 代码中的硬编码凭证已移除
- ✅ `.env.example` 模板已创建

---

## 🚀 上传步骤

### 步骤 1：在 GitHub 上创建新仓库

1. 登录 [GitHub.com](https://github.com)
2. 点击右上角 `+` → `New repository`
3. 填写信息：
   - **Repository name**: `logistics-agent`（或您喜欢的名字）
   - **Description**: `基于 Google ADK 和 Gemini 2.0 的智能物流代理系统`
   - **Visibility**: 选择 `Public` 或 `Private`
   - ⚠️ **不要勾选** "Initialize with README"（因为本地已有）
4. 点击 **Create repository**

### 步骤 2：初始化本地 Git 仓库

在项目根目录 `E:\Agent\logistics_agent‌` 打开 PowerShell，执行以下命令：

```powershell
# 初始化 Git 仓库
git init
```

### 步骤 3：验证将要提交的文件

```powershell
# 添加所有文件
git add .

# 查看将要提交的文件
git status

# 🔍 重要：确认以下文件 NOT 在列表中：
#   - .env（包含真实 API Key）
#   - logs/ 下的日志文件
#   - test_*.py 测试文件
```

**预期输出示例：**
```
On branch master

No commits yet

Changes to be committed:
  (use "git rm --cached <file>..." to unstage)
        new file:   .env.example
        new file:   .gitignore
        new file:   README.md
        new file:   config/config.yaml
        ...
```

### 步骤 4：提交到本地仓库

```powershell
# 创建首次提交
git commit -m "Initial commit: 物流 AI 代理系统 v1.0

- 基于 Google ADK 和 Gemini 2.0
- 支持订单创建、查询、追踪等完整物流业务流程
- 包含 20+ 个专业物流工具
- CLI 和 Web 双模式界面
- 完善的日志和错误处理"
```

### 步骤 5：关联远程仓库并推送

⚠️ **替换下面的 `YOUR_USERNAME` 和 `YOUR_REPO_NAME` 为您的实际信息！**

```powershell
# 添加远程仓库
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git

# 设置主分支名称
git branch -M main

# 推送到 GitHub（首次推送）
git push -u origin main
```

### 步骤 6：验证上传

1. 访问您的 GitHub 仓库：`https://github.com/YOUR_USERNAME/YOUR_REPO_NAME`
2. 检查：
   - ✅ README.md 显示正常
   - ✅ 目录结构完整
   - ✅ `.env` 文件**没有**被上传
   - ✅ `.env.example` 文件存在
   - ✅ 没有日志文件

---

## 🔄 后续更新代码

以后修改代码后，使用以下命令推送更新：

```powershell
# 查看修改的文件
git status

# 添加修改的文件
git add .

# 提交更改
git commit -m "描述您的修改内容"

# 推送到 GitHub
git push
```

---

## 🔐 安全检查

### 检查敏感文件是否被忽略

```powershell
# 查看被忽略的文件
git status --ignored

# 应该看到 .env 在 ignored 列表中
```

### 如果不小心提交了 .env 文件

**立即执行以下步骤：**

```powershell
# 1. 从 Git 中移除（但保留本地文件）
git rm --cached .env

# 2. 提交移除操作
git commit -m "Remove .env from version control"

# 3. 推送到 GitHub
git push

# 4. 立即撤销泄露的 API Key
# 访问 https://ai.google.dev/ 撤销并重新生成 API Key
```

⚠️ **注意**：即使删除了文件，Git 历史记录中仍然存在。如果 API Key 已泄露，必须：
1. 立即撤销该 API Key
2. 生成新的 API Key
3. 使用 BFG Repo-Cleaner 清理 Git 历史（高级操作）

---

## 🎯 快速命令汇总

```powershell
# 完整的上传流程（复制粘贴执行）
git init
git add .
git status                    # 确认 .env 被忽略
git commit -m "Initial commit: 物流 AI 代理系统"
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
git branch -M main
git push -u origin main
```

---

## 📝 团队协作

### 克隆项目后的设置

其他团队成员克隆项目后需要：

```powershell
# 1. 克隆仓库
git clone https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
cd YOUR_REPO_NAME

# 2. 安装依赖
pip install -r requirements.txt

# 3. 复制并配置环境变量
cp .env.example .env

# 4. 编辑 .env 文件，填入自己的 API Key
# notepad .env  # Windows
# 或使用您喜欢的编辑器
```

---

## ❓ 常见问题

### Q: 如何更改仓库为私有？
A: 访问 GitHub 仓库 → Settings → Danger Zone → Change visibility

### Q: 推送时要求输入用户名密码？
A: GitHub 已不支持密码认证，请使用：
- Personal Access Token（推荐）
- SSH Key

生成 Token：GitHub Settings → Developer settings → Personal access tokens

### Q: 如何添加 LICENSE？
A: GitHub 仓库页面 → Add file → Create new file → 文件名输入 `LICENSE`，GitHub 会提供模板选择

---

## 🎉 完成！

恭喜！您的物流 AI 代理系统已成功上传到 GitHub。

接下来可以：
- 📝 完善文档和使用示例
- 🏷️ 添加 Topics 标签便于发现
- ⭐ 分享给其他开发者
- 🔧 持续改进和维护

---

**需要帮助？** 如有问题，请提交 Issue 或查阅 [GitHub 文档](https://docs.github.com/)。

