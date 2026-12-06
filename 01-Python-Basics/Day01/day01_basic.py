print("Hello, Python!");
print("我的AI应用开发之路开始了！");

#任务一：安装好python解释器，安装好vs code和把python解释器导入到vs code中，并完成第一次python代码运行
print("Hello AI");
print("2026-11-29，我开始学习AI应用开发");

#任务二：1.变量与数据类型
name = "AI Agent"
age = 1
price = 15.5
is_learning = True
print(name, age, price, is_learning)

#任务二：2.条件判断
salary = 12000
if salary >= 10000:
    print("达成目标薪资")
else:
    print("继续提升能力")

#任务二：3.循环
jobs = ["AI应用开发", "Agent开发", "RAG开发"]
for job in jobs:
    print(job)

#计算从1加到5的和
total = 0
n = 1
while n <= 5:
    total = total + n
    n = n + 1
print("1到5的和：", total)

#任务二：4.函数
def calculate_salary(monthly_salary):
    annual_salary = monthly_salary * 12
    return annual_salary
print(calculate_salary(12000))

#作务三：完成三个编程练习（60分钟）
#练习一：薪资计算器
#编写一个程序，输入月薪，计算年薪。
#要求：使用函数，并考虑12薪和13薪两种情况。
#输入月薪和薪资月数
def calculate_salary(monthly_salary, salary_months):
    annual_salary = monthly_salary * salary_months
    return annual_salary
print(calculate_salary(12000, 13))


#任务三：练习二：AI岗位分类
#创建一个包含5个AI岗位的列表，使用循环逐一输出岗位名称。
#要求：能够增加和删除岗位。
#opt=1：增加；opt=2：删除;job_name岗位名称

def AIJobOPT(AI_jobs, opt, AIjob_name):
    if opt == 1:
        AI_jobs.append(AIjob_name)
    if opt == 2:
        AI_jobs.remove(AIjob_name)
    for AI_job in AI_jobs:
        print(AI_job)
AI_jobs = ["AI应用开发", "Agent应用开发", "RAG应用开发", "AI数据工程", "AI数据评测"]    
AIJobOPT(AI_jobs, 1, "AI数据分析")
AIJobOPT(AI_jobs, 2, "AI应用开发")


# 任务三：练习三：求职薪资判断
# 输入一个期望月薪：
# - 低于8000：继续积累基础能力
# - 8000～9999：可以尝试初级岗位
# - 10000～15000：达到目标薪资区间
# - 高于15000：需要更强的项目和技术能力
# 要求：使用if、elif、else完成判断。
def salary_evaluation(salary_expectation):
    if salary_expectation < 8000:
        print("继续积累基础能力")
    elif salary_expectation < 9999:
        print("可以尝试初级岗位")
    elif salary_expectation < 15000:
        print("达到目标薪资区间")
    else:
        print('需要更强的项目和技术能力')
salary_evaluation(15000)



#===============================================
#任务三修改后：
#作务三：完成三个编程练习（60分钟）
#练习一：薪资计算器
#编写一个程序，输入月薪，计算年薪。
#要求：使用函数，并考虑12薪和13薪两种情况。
#输入月薪和薪资月数
# def calculate_salary(monthly_salary, salary_months):
#     annual_salary = monthly_salary * salary_months
#     return annual_salary
# salary = float(input("请输入月薪："))
# months = int(input("请输入薪资月数(12或13)："))
# print(calculate_salary(salary, months))

# def calculate_salary(monthly_salary, salary_months):
#     return monthly_salary * salary_months
# salary = float(input("请输入月薪："))
# months = int(input("请输入薪资月数(12或13)："))
# result = calculate_salary(salary, months)
# print(result)

#没有加break，不会退出循环
def calculate_salary(monthly_salary, salary_months):
    return monthly_salary * salary_months
salary = float(input("请输入月薪："))
months = int(input("请输入薪资月数(12或13)："))
while True:
    if months == 12 or months == 13:
        result = calculate_salary(salary, months)
        print(result)
    else:
        months = int(input("请输入薪资月数(12或13)："))


def calculate_salary(monthly_salary, salary_months):
    return monthly_salary * salary_months
salary = float(input("请输入月薪："))
months = int(input("请输入薪资月数(12或13)："))
while True:
    if months == 12 or months == 13:
        result = calculate_salary(salary, months)
        print(result)
        break;
    else:
        months = int(input("输入错误，请重新输入薪资月数(12或13)："))

#任务三：练习二：AI岗位分类
#创建一个包含5个AI岗位的列表，使用循环逐一输出岗位名称。
#要求：能够增加和删除岗位。
#opt=1：增加；opt=2：删除;job_name岗位名称

def AIJobOPT(AI_jobs, opt, AIjob_name):
    if opt == 1:
        AI_jobs.append(AIjob_name)
    elif opt == 2:
        if AIjob_name in AI_jobs:
            AI_jobs.remove(AIjob_name)
        else:
            print("要删除的岗位名称不存在");
    else:
        print("无效操作")
    for AI_job in AI_jobs:
        print(AI_job)
AI_jobs = ["AI应用开发", "Agent应用开发", "RAG应用开发", "AI数据工程", "AI数据评测"]    
AIJobOPT(AI_jobs, 1, "AI数据分析")
AIJobOPT(AI_jobs, 2, "AI应用开发")


def AIJobOPT(AI_jobs, opt, AIjob_name):
    if opt == 1:
        AI_jobs.append(AIjob_name)
    elif opt == 2:
        if AIjob_name in AI_jobs:
            AI_jobs.remove(AIjob_name)
        else:
            print("该岗位不存在");
    else:
        print("无效操作")
    for AI_job in AI_jobs:
        print(AI_job)
AI_jobs = ["AI应用开发", "Agent应用开发", "RAG应用开发", "AI数据工程", "AI数据评测"]    
AIJobOPT(AI_jobs, 1, "AI数据分析")
AIJobOPT(AI_jobs, 2, "AI")


# 任务三：练习三：求职薪资判断
# 输入一个期望月薪：
# - 低于8000：继续积累基础能力
# - 8000～9999：可以尝试初级岗位
# - 10000～15000：达到目标薪资区间
# - 高于15000：需要更强的项目和技术能力
# 要求：使用if、elif、else完成判断。
def salary_evaluation(salary_expectation):
    if salary_expectation < 8000:
        print("继续积累基础能力")
    elif salary_expectation <= 9999:
        print("可以尝试初级岗位")
    elif salary_expectation <= 15000:
        print("达到目标薪资区间")
    else:
        print('需要更强的项目和技术能力')
salary_evaluation(9999)

#增加输入期望月薪的操作2026.12.1
def salary_evaluation(salary_expectation):
    if salary_expectation < 8000:
        print("继续积累基础能力")
    elif salary_expectation <= 9999:
        print("可以尝试初级岗位")
    elif salary_expectation <= 15000:
        print("达到目标薪资区间")
    else:
        print('需要更强的项目和技术能力')
salary = float(input("请输入一个期望月薪："))
salary_evaluation(salary)