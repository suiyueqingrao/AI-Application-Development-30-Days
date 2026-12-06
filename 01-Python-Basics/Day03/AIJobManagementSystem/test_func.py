import json
from salary import calculate_salary
# 2. 功能要求
# 编号	功能	要求
# 1	初始化岗位数据	创建至少3个岗位
def Init_AI_jobs(jobs):
    AI_jobs = jobs
# 2	保存数据	将岗位数据写入 JSON
def save_data(filename, jobs):
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(jobs, file, ensure_ascii=False, indent=4)
# 3	读取数据	从 JSON 文件读取岗位
def read_data(filename):
    with open(filename, "r", encoding="utf-8") as file:
        return json.load(file)
# 4	查询岗位	根据岗位名称查询薪资
def query_job(jobs_json, name):
    #方法一for循环：
    for job in jobs_json:
        if job["name"] == name:
            print(name, "的薪资是：",job["salary"])
    #方法二：列表推导式，注意job是一个列表
    # job = [job for job in jobs_json if job["name"] == name]
    # print(job[0]["salary"])
# 5	修改薪资	修改指定岗位的薪资
def modify_salary(jobs_json, name, salary):
    for job in jobs_json:
        if job["name"] == name:
            job["salary"] = salary
# 6	增加岗位	添加一个新岗位
def add_job(jobs_json, name, salary, city, skills):
    #创建空字典job={}，创建空集合job=Set()
    job = {}
    job["name"] = name
    job["salary"] = salary
    job["city"] = city
    job["skills"] = skills
    jobs_json.append(job)

# 7	异常处理	文件不存在时能够提示
def fileNotFoundError(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            file.read()
        return True
    except FileNotFoundError:
        print("文件不存在！")
        return False
# 8	模块调用	从 salary.py 调用薪资计算函数
#报错，因为没有使用函数，整个文件都会重新执行，salary.py会重新创建，所以里面的函数会消失
def call_module():
    return calculate_salary(15000, 13)

