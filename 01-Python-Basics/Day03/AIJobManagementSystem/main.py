from test_func import *
from pathlib import Path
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
# 1. 项目目录
# 在 Day 3 文件夹中创建：
# Day03/
# ├── main.py
# ├── AI_jobs.json
# └── salary.py
#创建salary.py和AI_jobs.json文件
salary_name = Path(__file__).parent / "salary.py"
AI_jobs_json_name = Path(__file__).parent / "AI_jobs.json"
create_file(salary_name)
create_file(AI_jobs_json_name)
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
Init_AI_jobs(AI_jobs)
# 2	保存数据	将岗位数据写入 JSON
#多次调用会多次保存，后面查询岗位的时候会出错
# save_data(AI_jobs_json_name, AI_jobs)
# 3	读取数据	从 JSON 文件读取岗位
print("1. 查看全部岗位")
jobs_json = read_data(AI_jobs_json_name)
print(jobs_json)
# 4	查询岗位	根据岗位名称查询薪资
print("2. 查询岗位薪资")
query_job_name = input("请输入岗位名称：")
query_job(jobs_json, query_job_name)
# 5	修改薪资	修改指定岗位的薪资
print("3. 修改岗位薪资")
modify_job_name = input("请输入要修改岗位薪资的岗位名称：")
print("请输入", modify_job_name, "要修改的岗位薪资：")
update_salary = float(input())
modify_salary(jobs_json, modify_job_name, update_salary)
job = [job for job in jobs_json if job["name"] == modify_job_name]
print("修改后的岗位：", job)
# 6	增加岗位	添加一个新岗位
name = input("请输入新岗位的名称：")
salary = float(input("请输入新岗位的薪资："))
city = input("请输入新岗位的城市：")
skills = []
print("请输入新岗位的技术：")
while True:
    skill = input()
    if skill == "q":
        break
    else:
        skills.append(skill)
add_job(jobs_json, name, salary, city, skills)
print(jobs_json)
# 7	异常处理	文件不存在时能够提示
fileNotFoundError(salary_name)
# 8	模块调用	从 salary.py 调用薪资计算函数
result = call_module()
print("年薪为：", result)
print("5. 保存岗位数据")
save_data(AI_jobs_json_name, AI_jobs)


