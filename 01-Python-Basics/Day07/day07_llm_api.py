#二、Day07：LLM API 基础
#任务一：理解 LLM API 的基本概念
#验证openai安装
import openai
print(openai.__version__)
#安全要求：不要把 API Key 直接写在 Python 文件里，也不要上传到 GitHub。
from openai import OpenAI
import os
#OpenAI创建API客户端，api_key读取API密钥
client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)
#model：指定调用的模型，role：表示消息角色，content:消息具体内容
response = client.chat.completions.create(
    model="gpt-5.5-2026-04-23",
    messages=[
        {
            "role": "user",
            "content": "你好，请用简单的语言介绍什么是AI应用开发。"
        }
    ]
)
#真实API返回的对象
# #读取模型生成的文本
# print(response.choices[0].message.content)

# # 任务一：打印响应 ID
# print(response.id)

# # 任务二：打印模型名称
# print(response.model)

# # 任务三：打印模型生成的回答
# print(response.choices[0].message.content)

#python字典
print(response["id"])
print(response["model"])
print(response["choices"][0]["message"]["content"])