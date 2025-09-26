# 提示词工程与情感分析示例项目

本项目展示了如何使用阿里云 DashScope API 进行提示词工程和情感分析的实践示例。

## 项目结构

```
.
├── 1-情感分析-Deepseek-阿里代理.py    # 情感分析示例代码
├── 1-情感分析-Deepseek-阿里代理.ipynb  # 情感分析 Jupyter 笔记本
├── 2-提示词工程使用.py                 # 提示词工程示例代码
├── 2-提示词工程使用.ipynb              # 提示词工程 Jupyter 笔记本
└── 笔记20250403.txt                   # 项目笔记
```

## 功能说明

### 1. 情感分析
- 使用 Deepseek-r1 模型进行文本情感分析
- 可以判断产品评论的正负向情感
- 支持自定义系统提示词和用户输入

### 2. 提示词工程
- 使用 Deepseek-v3 模型进行提示词工程实践
- 支持文本和 JSON 格式的输出
- 包含流量套餐产品选择条件的识别示例

## 环境要求

- Python 3.x
- dashscope 库
- 阿里云 DashScope API Key

## 使用说明

1. 安装依赖：
```bash
pip install dashscope
```

2. 配置 API Key：
- 在环境变量中设置 `DASHSCOPE_API_KEY`
- 或在代码中直接设置 `dashscope.api_key`

3. 运行示例：
- 情感分析：运行 `1-情感分析-Deepseek-阿里代理.py`
- 提示词工程：运行 `2-提示词工程使用.py`

## 注意事项

- 请确保 API Key 的安全性，不要将其直接硬编码在代码中
- 建议使用环境变量或配置文件来管理 API Key
- 代码中的示例仅供参考，可以根据实际需求进行修改和扩展

## 参考资料

- [DashScope API 文档](https://help.aliyun.com/zh/dashscope/)
- [Deepseek 模型文档](https://help.aliyun.com/zh/dashscope/developer-reference/deepseek) 