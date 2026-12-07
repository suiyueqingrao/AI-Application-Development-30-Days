#Prompt提示词工程
#任务四：理解Prompt的组成
#Prompt是我们向模型提供的任务指令和上下文
#一个好的Prompt通常需要考虑：五要素
# 角色：指定模型扮演什么角色
# 任务：告诉模型要做什么
# 背景：提供必要信息
# 约束：限定回答范围
# 输出格式：规定回答形式
# 你是一名专业的AI技术岗位分析师

# 请分析以下岗位：
# 岗位名称：Agent开发工程师
# 薪资：13000元
# 城市：深圳
# 技术：Python、LLM、LangChain、Agent

# 请完成：
# 1.分析岗位职责。
# 2.提取核心技术要求。
# 3.分析需要掌握的知识。
# 4.给出初学者学习建议。

# 要求：
# 只能根据提供的信息进行分析。
# 如果信息不足，请明确说明。
# 使用分点形式回答。

#任务五：编写 AI 岗位分析助手
#第一步：定义岗位数据
AI_job = {
    "name": "Agent开发工程师",
    "salary": 13000,
    "city": "深圳",
    "skills": ["Python", "LLM", "LangChain", "Agent"]
}
#第二步：构建Prompt
def build_prompt(job):
    prompt = f"""
    请分析以下AI岗位：

    岗位名称：{job["name"]}
    岗位薪资：{job["salary"]}
    工作城市：{job["city"]}
    技术要求：{",".join(job["skills"])}

    请完成以下任务：
    1. 分析岗位的主要工作职责。
    2. 提取核心技术要求。
    3. 分析学习该岗位需要掌握的知识。
    4. 给出初学者的学习建议。

    请使用清晰的分点形式回答。
    """
    return prompt
#第三步：调用模型
import os
from openai import OpenAI
# client = OpenAI(
#     # api_key=os.getenv("OPENAI_KEY_API")
#     # api_key=os.getenv("OPENAI_API_KEY")
# )
#增加缺失密钥检查
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise ValueError("没有找到OPENAI_API_KEY")
client = OpenAI(api_key=api_key)


def analyze(job):
    prompt = build_prompt(job)
    response = client.responses.create(
        #指定使用哪个模型
        model="gpt-5.5-2026-04-23",
        #提供模型行为指令
        instructions="你是一名专业的AI技术岗位分析助手，请客观分析，不要编造岗位信息。",
        #提供本次任务的输入内容
        input=prompt
    )
    return response.output_text
result = analyze(AI_job)
print(result)





