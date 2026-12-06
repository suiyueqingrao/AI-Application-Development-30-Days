# 五、综合实战：AI岗位数据存储系统（60分钟）
# 今天要完成一个小型程序，把 Day 2 的 AI 岗位管理系统升级成能够持久保存数据的系统。
# 1. 项目目录
# 在 Day 3 文件夹中创建：
# Day03/
# ├── main.py
# ├── AI_jobs.json
# └── salary.py
# 2. 功能要求
# 编号	功能	要求
# 1	初始化岗位数据	创建至少3个岗位
# 2	保存数据	将岗位数据写入 JSON
# 3	读取数据	从 JSON 文件读取岗位
# 4	查询岗位	根据岗位名称查询薪资
# 5	修改薪资	修改指定岗位的薪资
# 6	增加岗位	添加一个新岗位
# 7	异常处理	文件不存在时能够提示
# 8	模块调用	从 salary.py 调用薪资计算函数

# 3. 参考运行效果
# ====== AI岗位管理系统 ======

# 1. 查看全部岗位
# 2. 查询岗位薪资
# 3. 修改岗位薪资
# 4. 添加新岗位
# 5. 保存岗位数据
# 6. 退出程序

# 请输入操作编号：


#=========================================================
# 1. 项目目录
# 在 Day 3 文件夹中创建：
# Day03/
# ├── main.py
# ├── AI_jobs.json
# └── salary.py
import json
from pathlib import Path
#指定文件路径
main_dir = Path(__file__).parent / "main.py"
AI_jobs_dir = Path(__file__).parent / "AI_jobs.json"
salary_dir = Path(__file__).parent / "salary.py"
# print(main_dir)
#在Day3文件夹的AIJobManagementSystem中创建文件夹
#路径不能加双引号
# with open("main_dir", "w", encoding="utf-8") as file:
#     file.write("")
# with open("AI_jobs_dir", "w", encoding="utf-8") as file:
#     file.write("")
# with open("salary_dir", "w", encoding="utf-8") as file:
    # file.write("")
with open(main_dir, "w", encoding="utf-8") as file:
    file.write("")
with open(AI_jobs_dir, "w", encoding="utf-8") as file:
    file.write("")
with open(salary_dir, "w", encoding="utf-8") as file:
    file.write("")
# 2. 功能要求
# 编号	功能	要求
# 1	初始化岗位数据	创建至少3个岗位
AI_jobs = [
    {
        "name": "AI应用开发工程师",
        "salary": 15000,
        "city": "北京",
        "skills": ["python", "LLM API", "FastAPI"]
    },
    {
        "name": "Agent开发工程师",
        "salary": 13000,
        "city": "深圳",
        "skills": ["prompt", "LangGraph", "LangChain"]
    },
    {
        "name": "RAG开发工程师",
        "salary": 12000,
        "city": "杭州",
        "skills": ["Embedding", "Hybrid Search", "Recall"]
    }
]
# 2	保存数据	将岗位数据写入 JSON
with open(AI_jobs_dir, "a", encoding="utf-8") as file:
    json.dump(AI_jobs, file, ensure_ascii=False, indent=4)
# 3	读取数据	从 JSON 文件读取岗位
with open(AI_jobs_dir, "r", encoding="utf-8") as file:
    AI_jobs_json = json.load(file)
print("读取数据：",AI_jobs_json)
# 4	查询岗位	根据岗位名称查询薪资
#方法一for循环：
name = input("请输入岗位名称：")
for job in AI_jobs_json:
    if job["name"] == name:
        print(name, "的薪资是：",job["salary"])
#方法二：列表推导式，注意job是一个列表
job = [job for job in AI_jobs_json if job["name"] == name]
print(job[0]["salary"])
# 5	修改薪资	修改指定岗位的薪资
name = input("请输入岗位名称：")
#报错
# salary = float(input("请输入", name, "要修改的薪资："))
print("请输入", name, "要修改的薪资：")
salary = float(input())
for job in AI_jobs_json:
    if job["name"] == name:
        job["salary"] = salary
        print(name, "的薪资是：",job["salary"])
# 6	增加岗位	添加一个新岗位
#创建空字典job={}，创建空集合job=Set()
job = {}
job["name"] = name
job["salary"] = salary
job["city"] = city
job["skills"] = skills
AI_jobs_json.append(job)
print(AI_jobs_json)

# 7	异常处理	文件不存在时能够提示
try:
    with open("test.txt", "r", encoding="utf-8") as file:
        file.read()
except FileNotFoundError:
    print("文件不存在！")
# 8	模块调用	从 salary.py 调用薪资计算函数
#报错，因为没有使用函数，整个文件都会重新执行，salary.py会重新创建，所以里面的函数会消失
from salary import calculate_salary
result = calculate_salary(15000, 13)
print("年薪为：", result)