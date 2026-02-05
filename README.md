# MiniSoft 考勤监控系统 (WeChat Cloud Run 版本)

此项目已适配微信云托管 (Weixin Cloud Run) 结构。

## 项目结构

```
.
├── Dockerfile              # 容器构建文件
├── config.py               # 配置文件
├── run.py                  # 启动入口
├── requirements.txt        # 依赖列表
└── wxcloudrun              # 应用源码
    ├── __init__.py         # Flask App 初始化
    ├── core.py             # 核心逻辑 (爬虫)
    ├── views.py            # 路由视图
    └── templates           # 前端模板
        └── index.html
```

## 本地运行

1. 安装依赖：
   ```bash
   pip install -r requirements.txt
   ```

2. 启动服务：
   ```bash
   python run.py
   ```
   
   注意：`run.py` 默认监听端口 80。如果在 Windows 非管理员权限下运行报错，请修改 `run.py` 中的端口为 5000 或其他端口。

3. 访问：
   打开浏览器访问 [http://localhost](http://localhost) (或配置的端口)。
   在页面输入框中输入考勤卡号（如 `10309`）并点击“开始监控”。

## 部署到微信云托管

本项目包含 standard `Dockerfile`，可直接通过微信云托管控制台部署，或使用 CLI 工具部署。
服务默认监听端口 80。

## API 说明

- **GET /api/worktime**
    - 参数: `user_id` (必需)
    - 示例: `/api/worktime?user_id=10309`
