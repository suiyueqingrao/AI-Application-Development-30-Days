#任务一：列表list
AI_jobs = ["AI应用开发", "Agent开发", "RAG开发", "AI数据工程", "AI数据评测"]
#1.查看列表
print("1.查看列表", AI_jobs)
#2.获取第一个元素
print("2.获取第一个元素", AI_jobs[0])
#3.增加岗位
AI_jobs.append("AI产品经理")
print("3.增加岗位", AI_jobs)
#4.修改岗位
AI_jobs[0] = "AI智能体开发"
print("4.修改岗位", AI_jobs)
#5.删除岗位
#按内容删除
AI_jobs.remove("RAG开发")
print("5.1按内容删除岗位", AI_jobs)
#按位置删除，从0开始
AI_jobs.pop(0)
print("5.2按位置删除岗位",AI_jobs)
#6.遍历列表
print("6.遍历列表：")
for job in AI_jobs:
    print(job)
#7.查看列表长度
print("7.查看列表长度", len(AI_jobs))

#列表list练习： 自己创建一个包含5个AI岗位的列表，完成增加、删除、修改和遍历。
Jobs = ["AI产品经理", "人工智能开发", "AI漫剧", "AI智能体开发", "AI应用开发"]
print(Jobs)
#增加
Jobs.append("Agent开发")
print("增加", Jobs)
#删除
#按内容删除
Jobs.remove("人工智能开发")
print("按内容删除", Jobs)
#按位置删除，AI智能体开发
Jobs.pop(2)
print("按位置删除", Jobs)
#修改
Jobs[1] = "AI视频"
print("修改", Jobs)
#遍历
for job in Jobs:
    print("遍历", job)
#长度
print("长度", len(Jobs))

#任务二：元组tuple
#元组和列表类似，但元组创建后不能修改其中的元素
AI_models = ("GPT", "deepseek", "豆包", "通义千问")
print("AI大模型", AI_models)
#1.获取第一个元素
print("1.获取第一个元素", AI_models[0])
#2.获取元组长度
print("2.获取元组长度", len(AI_models))

#练习： 创建一个元组，存储你了解的4个大模型名称，并输出第二个模型。
models = ("claude", "gemini", "grok", "llama")
print(models)
#输出第二个模型
print("输出第二个模型", models[1])
#长度
print("长度", len(models))

#任务三：字典dict
AI_job = {
    "岗位名称": "AI应用开发工程师",
    "薪资": 12000,
    "城市": "深圳",
    "经验要求": "1-3年"
}

#1.获取岗位名称
print("岗位名称：", AI_job["岗位名称"])
#2.获取薪资
print("薪资：", AI_job["薪资"])
#3.增加信息
AI_job["学历要求"] = "本科"
print(AI_job["学历要求"])
#4.修改信息
AI_job["薪资"] = 15000
print("修改信息", AI_job["薪资"])
#5.删除信息
del AI_job["城市"]
#报错，因为已经删除了
#print("删除信息：", AI_job["城市"])
#6.遍历字典
print("遍历字典：")
for key, value in AI_job.items():
    print(key, value)
#7.获取所有键
print("获取所有键：", AI_job.keys())
#8.获取所有值
print("获取所有值：",AI_job.values())
#9.安全获取某个键对应的值
print("安全获取某个键对应的值：",AI_job.get("薪资"))

#练习： 自己创建一个AI应用开发岗位字典，至少包含岗位名称、薪资、城市、技术要求四个字段。
aiJobDict = {
    "岗位名称": "AI应用开发",
    "薪资": 15000,
    "城市": "北京",
    "技术": "python"
}
aiJobDict["经验要求"] = "1-2年"
print(aiJobDict["经验要求"])
del aiJobDict["技术"]
aiJobDict["城市"] = "深圳"
print(aiJobDict.keys())
print(aiJobDict.values())
print(aiJobDict.get("城市"))
for key, value in aiJobDict.items():
    print(key, value)

#任务四：集合set
AI_skills = {
    "python",
    "SQL",
    "RAG",
    "Agent",
    "python"
}
print(AI_skills)
#1.添加元素
AI_skills.add("FastAPI")
print("添加元素：", AI_skills)
#2.删除元素
AI_skills.discard("SQL")
print("删除元素：", AI_skills)
#集合常用于数据去重、交集、并集
skills_A = {"python", "SQL", "RAG"}
#FastAI修改为FastAPI
# skills_B = {"python", "RAG", "FastAI"}
skills_B = {"python", "RAG", "FastAPI"}

#3.并集：两个集合所有不重复的元素
print(skills_A | skills_B)
#4.交集：两个集合共同拥有的元素
print(skills_A & skills_B)
#5.差集：A中有，B中没有的元素
print(skills_A - skills_B)

#练习： 创建两个技能集合，找出它们共同拥有的技能。
s_A = {"python", "SQL", "RAG", "python"}
s_B = {"SQL", "Agent", "RAG", "Java"}
print(s_A)
print(s_B)
s_A.add("HTML")
print(s_A)
s_A.discard("HTML")
print(s_A)
print(s_A | s_B)
print(s_A & s_B)
print(s_A - s_B)

#假设你正在收集AI招聘信息，需要用Python管理岗位数据。
#要求：
#1. 创建至少3个AI岗位。
#2. 每个岗位使用一个字典记录信息。
#3. 将多个岗位放入一个列表。
#4. 使用循环输出所有岗位。
#5. 查询指定岗位的薪资。
#6. 修改一个岗位的薪资。
#7. 增加一个新岗位。
#8. 删除一个岗位。

#1. 创建至少3个AI岗位。
#2. 每个岗位使用一个字典记录信息。
#3. 将多个岗位放入一个列表。
#薪资应该用数字，而不是用字符串
# AI_jobs = [
#     {
#         "name": "AI应用开发工程师",
#         "salary": "15000",
#         "city": "北京",
#         "skill": ["python", "SQL", "LLM API", "FastAPI"]
#     },
#     {
#         "name": "Agent开发工程师",
#         "salary": "12000",
#         "city": "上海",
#         "skill": ["python", "Agent", "RAG"]
#      },
#      {
#         "name": "AI数据评测工程师",
#          "salary": "13000",
#          "city": "深圳",
#          "skill": ["python", "SQL", "Pandas"]
#     }
# ]
#修改
AI_jobs = [
    {
        "name": "AI应用开发工程师",
        "salary": 15000,
        "city": "北京",
        "skill": ["python", "SQL", "LLM API", "FastAPI"]
    },
    {
        "name": "Agent开发工程师",
        "salary": 12000,
        "city": "上海",
        "skill": ["python", "Agent", "RAG"]
     },
     {
        "name": "AI数据评测工程师",
         "salary": 13000,
         "city": "深圳",
         "skill": ["python", "SQL", "Pandas"]
    }
]

#4. 使用循环输出所有岗位。
print("使用循环输出所有岗位：")
for job in AI_jobs:
    print(job)
#5. 查询指定岗位的薪资。
print("查询第一个岗位的薪资：", AI_jobs[0]["salary"])
#6. 修改一个岗位的薪资。
#AI_jobs[2]是第三个岗位
# AI_jobs[2]["salary"] = 13000
# print("修改第二个岗位的薪资：", AI_jobs[2])
#修改注释和金额
AI_jobs[2]["salary"] = 15000
print("修改第三个岗位的薪资：", AI_jobs[2])
#7. 增加一个新岗位。
#Have修改为Hive
#AI_jobs.append({"name": "AI数据工程师", "salary": 14000, "city": "杭州", "skill": ["python", "SQL", "Pandas", "Linux", "Shell", "Have"]})
AI_jobs.append({"name": "AI数据工程师", "salary": 14000, "city": "杭州", "skill": ["python", "SQL", "Pandas", "Linux", "Shell", "Hive"]})
print("新岗位：", AI_jobs[3])
print("新岗位：", AI_jobs[3])
#8. 删除一个岗位。
#按索引位置删除AI数据评测工程师
AI_jobs.pop(2)
print("按索引位置删除AI数据评测工程师：")
for job in AI_jobs:
    print(job)
#按内容删除Agent开发工程师
#报错
#AI_jobs.remove("Agent开发工程师")
#AI_jobs.remove({
#        "name": "AI应用开发工程师",
#        "salary": "15000",
#        "city": "北京",
#        "skill": ["python", "SQL", "LLM API", "FastAPI"]}）
print("按内容删除Agent开发工程师：")
job = AI_jobs[1]
AI_jobs.remove(job)
for job in AI_jobs:
    print(job)
#建议写法，也有问题，遍历列表直接删除元素，可能会导致跳过下一个元素
# for job in AI_jobs:
#     if job["name"] == "Agent开发工程师":
#         AI_jobs.remove(job)
#新做法
AI_jobs = [job for job in AI_jobs if job["name"] != "Agent开发工程师"]
print(AI_jobs)

# 4. 我再给你一个小练习
# 假设有下面三个岗位：
AI_jobs = [    
    {"name": "AI应用开发", "salary": 12000},    
    {"name": "Agent开发", "salary": 15000},    
    {"name": "RAG开发", "salary": 18000}
]
# 请你自己写一段代码：
# 要求：删除薪资低于15000的岗位，最后输出剩余岗位。
#按位置索引删除
#有问题
# for i in range(2):
#     if AI_jobs[i]["salary"] < 15000:
#         AI_jobs.pop(i)
# print(AI_jobs)
#按内容删除
#有问题，会漏删
# for job in AI_jobs:
#     if job["salary"] < 15000:
#         AI_jobs.remove(job)
# print(AI_jobs)
# # 提示：需要使用 for、if 和字典取值。
#方法一：
for i in range(len(AI_jobs)-1, -1, -1):
    if AI_jobs[i]["salary"] < 15000:
        AI_jobs.pop(i)
print(AI_jobs)
#方法二：
new_jobs = []
for job in AI_jobs:
    if job["salary"] >= 15000:
        new_jobs.append(job)
AI_jobs = new_jobs
#方法三
print(AI_jobs)
AI_jobs = [job for job in AI_jobs if job["salary"]>=15000]
print(AI_jobs)


#认识JSON
import json
data = {
    "name": "AI Agent",
    "type": "智能体"
}
#Python字典转换为JSON字符串
json_data = json.dumps(data, ensure_ascii=False)
print(json_data)
#JSON字符串转换为Python字典
python_data = json.loads(json_data)
for key, value in python_data.items():
    print(key, value)
