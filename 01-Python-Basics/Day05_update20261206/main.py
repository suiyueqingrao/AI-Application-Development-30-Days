# 任务5：综合测试（25分钟）
# 设计一个菜单：
# ====== AI岗位管理系统 ======

# 1. 查看所有岗位
# 2. 添加岗位
# 3. 查询岗位
# 4. 修改岗位薪资
# 5. 删除岗位
# 6. 退出系统

# 请输入操作编号：


# 要求使用 while 循环，让用户可以连续操作，输入6时退出。
from ai_job import *
from job_manager import *
from pathlib import Path
#岗位数据
# AI_jobs = [
#     AIJob("AI应用开发工程师", 15000, "北京", ["Python", "LLM API"]),
#     AIJob("Agent开发工程师", 13000, "深圳", ["Python", "Agent"]),
#     AIJob("RAG开发工程师", 12000, "杭州", ["Python", "RAG"])
# ]
# AIJobs = JobManagementSystem(AI_jobs)
#岗位JSON文件的路径
filePath = Path(__file__).parent / "AI_jobs.json"
#程序启动时自动加载JSON
AIJobs = JobManagementSystem("")
AIJobs.AI_jobs = AIJobs.load_jobs(filePath)
#新岗位
#固定岗位
# new_job = AIJob("AI数据评测", 13000, "深圳", ["SQL", "Python"])
while True:
    print("\n===== AI岗位管理系统 =====")
    print("1. 查看岗位")
    print("2. 添加岗位")
    print("3. 查询岗位")
    print("4. 修改岗位薪资")
    print("5. 删除岗位")
    print("6. 退出系统")
    #因为main.py旧程序没有关，新程序也在执行中，那这两个程序会同时执行，这样会造成相互影响，停止旧程序按Ctrl+C
    try:
        choice = int(input("请输入操作编号："))
    except ValueError:
        print("数据错误，需要填入正确的数据类型")
        continue

    # # try:
    # choice = int(input("请输入操作编号："))
    # # except ValueError:
    # print("数据错误，需要填入正确的数据类型")
    #     # continue
    if choice == 1:
        print("\n展示所有岗位：")
        AIJobs.show_jobs()
    elif choice == 2:
        try:
            #让用户输入岗位
            name = input("请输入需要添加的新岗位名称：")
            salary = int(input("请输入需要添加的新岗位薪资："))
            city = input("请输入需要添加的新岗位城市：")
            skills = []
            while True:
                skill = input("请输入需要添加的新岗位技术或按q结束：")
                #调整append和判断skill=="q"的顺序，避免把q也添加到skills中
                # skills.append(skill)
                # if skill == "q":
                #     break
                if skill == "q":
                    break
                skills.append(skill)
            new_job = AIJob(name, salary, city, skills)
            AIJobs.add_job(new_job)
            # print(AIJobs.load_jobs(filePath))
            AIJobs.save_jobs(filePath, AIJobs)
            job_json = JobManagementSystem(AIJobs.load_jobs(filePath))
            job_json.show_jobs()
        except ValueError:
            print("数据错误！！")
    elif choice == 3:
        job_name = input("请输入要查询的岗位：")
        AIJobs.search_job(job_name)
    elif choice == 4:
        try:
            job_name = input("请输入要修改的岗位：")
            job_salary = int(input("请输入要修改的岗位薪资："))
            AIJobs.update_job(job_name, job_salary)
            AIJobs.save_jobs(filePath, AIJobs)
            job_json = JobManagementSystem(AIJobs.load_jobs(filePath))
        except ValueError:
            print("数据错误！！")
    elif choice == 5:
        job_name = input("请输入要删除的岗位：")
        AIJobs.delete_job(job_name)
        AIJobs.save_jobs(filePath, AIJobs)
        job_json = JobManagementSystem(AIJobs.load_jobs(filePath))
        job_json.show_jobs()
    elif choice == 6:
        print("系统已退出！！")
        break
    else:
        print("输入错误，请重新选择！！！")