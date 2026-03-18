# 导入必需的库（用于发送网络请求）
import requests
import json

# ########## 关键修改 ##########
# 替换成你自己的 DeepSeek API Key
API_KEY = "sk-4fbd707c464142d79188437d4ef8c90e"  # 改成你的真实Key
# #############################

# DeepSeek API 地址（固定不变）
API_URL = "https://api.deepseek.com/chat/completions"

def send_message(user_input):
    """定义函数：向 DeepSeek 发送消息并获取回复"""
    # 1. 设置请求头（告诉服务器请求格式和身份）
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {API_KEY}"
    }
    
    # 2. 构造要发送给 DeepSeek 的数据
    data = {
        "model": "deepseek-chat",  # 使用 DeepSeek 对话模型（固定值）
        "messages": [{"role": "user", "content": user_input}],  # 你的提问内容
        "temperature": 0.7,  # 回复随机性（0-1，越小越固定）
        "stream": False      # 非流式输出（直接返回完整回复）
    }
    
    try:
        # 3. 发送请求到 DeepSeek 服务器
        response = requests.post(API_URL, headers=headers, json=data)
        
        # ========== 新增调试信息 ==========
        print(f"\n【调试信息】请求状态码：{response.status_code}")
        print(f"【调试信息】服务器原始返回：{response.text}")
        # =================================
        
        response.raise_for_status()  # 检查请求是否成功
        
        # 4. 解析回复内容并返回
        result = response.json()
        return result["choices"][0]["message"]["content"]
    
    # 异常处理：捕获错误并提示
    except requests.exceptions.RequestException as e:
        return f"\n请求失败：{str(e)}\n【关键提示】请检查：1.API Key是否正确 2.API Key是否有余额 3.网络是否能访问DeepSeek"
    except KeyError as e:
        return f"\n解析回复失败：缺少字段 {str(e)}\n【关键提示】可能是API返回格式异常，建议检查API Key有效性"

def main():
    """主函数：实现交互式对话"""
    print("=== DeepSeek 智能助手（调试版）===")
    print("输入 'quit' 或 '退出' 可结束对话\n")
    
    # 循环对话：直到输入 quit/退出 才停止
    while True:
        user_input = input("你：")  # 获取你的输入
        
        # 退出条件
        if user_input.lower() in ["quit", "退出"]:
            print("DeepSeek：再见！")
            break
        
        # 空输入处理（避免发送空消息）
        if not user_input.strip():
            print("DeepSeek：请输入有效问题！")
            continue
        
        # 调用函数获取回复并打印
        print("DeepSeek：正在思考...")
        reply = send_message(user_input)
        print(f"DeepSeek：{reply}\n")

# 程序入口（固定写法）
if __name__ == "__main__":
    main()