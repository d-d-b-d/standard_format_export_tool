# 标准格式导出工具

这是一个基于Streamlit的Web应用，用于将标注JSON数据转换为YOLO格式。

## 功能特点

- **单文件模式**: 支持单个JSON文件转换为YOLO格式
- **批量模式**: 支持批量处理压缩包中的多个JSON文件
- **两种YOLO格式**:
  - 标准YOLO: 适用于目标检测任务（矩形框）
  - 多边形YOLO: 适用于实例分割任务（多边形顶点）

## 支持的格式

### 输入格式
- JSON格式的标注数据（符合指定结构）

### 输出格式
- YOLO格式的txt文件
- 支持标准YOLO格式（类别 + 中心点 + 宽高）
- 支持多边形YOLO格式（类别 + 多边形顶点坐标）

## 安装和运行

### 本地运行
```bash
# 安装依赖
pip install -r requirements.txt

# 运行应用
streamlit run app.py
```

### StreamCloud部署
1. 将代码推送到Git仓库
2. 在StreamCloud平台上创建新应用
3. 选择Git仓库并配置部署

## 使用说明

1. **单文件模式**:
   - 上传JSON文件
   - 选择导出格式（YOLO）
   - 选择YOLO类型（标准/多边形）
   - 点击转换并下载结果

2. **批量模式**:
   - 上传包含JSON文件的ZIP压缩包
   - 选择导出格式
   - 批量转换并下载结果压缩包

## 项目结构

```
standard_format_export_tool/
├── app.py              # 主应用文件
├── requirements.txt    # 依赖包列表
├── converters/         # 格式转换模块
│   └── yolo.py        # YOLO格式转换
└── utils/             # 工具模块
    └── file_ops.py    # 文件操作工具
```

## 注意事项

- 确保输入的JSON数据格式正确
- 多边形YOLO格式需要至少3个顶点
- 坐标会进行归一化处理（0-1范围）