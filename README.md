# 简历分析智能体 - 部署指南

## 📋 项目简介
基于AI的智能简历分析工具，支持PDF和Word文档解析，提供专业的简历评分和改进建议。

## 🚀 部署方式

### 方式一：Streamlit Cloud（推荐）
1. 将代码推送到GitHub仓库
2. 访问 [Streamlit Cloud](https://streamlit.io/cloud)
3. 连接GitHub账户并选择仓库
4. 配置环境变量：`OPENAI_API_KEY`
5. 点击Deploy

### 方式二：Heroku部署
1. 安装Heroku CLI
2. 创建Heroku应用：`heroku create your-app-name`
3. 设置环境变量：`heroku config:set OPENAI_API_KEY=your_key`
4. 部署：`git push heroku main`

### 方式三：Docker部署
```bash
# 构建镜像
docker build -t resume-analyzer .

# 运行容器
docker run -p 8501:8501 -e OPENAI_API_KEY=your_key resume-analyzer
```

### 方式四：Railway部署
1. 访问 [Railway](https://railway.app)
2. 连接GitHub仓库
3. 配置环境变量
4. 自动部署

## 🔧 环境变量
- `OPENAI_API_KEY`: OpenAI API密钥（必需）

## 📦 依赖包
- streamlit==1.39.0
- openai==1.57.2
- PyPDF2==3.0.1
- python-docx==1.1.2

## 🌐 访问地址
部署成功后，应用将在指定端口运行，用户可通过浏览器访问。