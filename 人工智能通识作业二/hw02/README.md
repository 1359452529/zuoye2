# hw02 任务二：DeepSeek Chatbot 实现

## 功能说明
- 基于 DeepSeek 官方 API 实现交互式对话
- 支持循环提问，输入 'quit' 或 '退出' 结束对话
- 包含异常处理，可提示 API Key/网络错误

## 运行环境
- Python 3.8+
- 依赖库：requests（版本 2.31.0）

## 运行步骤
1. 安装依赖：打开终端，进入 hw02 文件夹，执行 `pip install -r requirements.txt`
2. 配置 API Key：修改 `chatbot_deepseek.py` 第 5 行的 API_KEY 为自己的密钥
3. 运行代码：执行 `python chatbot_deepseek.py`
4. 开始对话：输入问题即可，例如“介绍一下Mamba模型”

## 示例运行效果