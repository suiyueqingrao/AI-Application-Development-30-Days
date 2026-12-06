# 一、学习 Class 和 Object（25分钟）
#我们可以先定义一个岗位类：
class AIJob:
    pass
#创建对象
job1 = AIJob()
job2 = AIJob()
print(job1)
print(job2)
# 练习一
# 请你自己完成：
# 1. 创建一个 AIJob 类。
# 2. 创建三个对象：job1、job2、job3。
# 3. 分别打印三个对象。
class AIJob:
    pass
job1 = AIJob()
job2 = AIJob()
job3 = AIJob()
print(job1)
print(job2)
print(job3)
# 二、学习 __init__() 和 self（25分钟）
class AIJob:
    def __init__(self, name, salary, city):
        self.name = name
        self.salary = salary
        self.city = city
job1 = AIJob("AI应用开发工程师", 15000, "北京")
job2 = AIJob("Agent开发工程师", 13000, "深圳")
print(job1.name)
print(job1.salary)
print(job1.city)
print(job2.name)
print(job2.salary)
print(job2.city)
# 练习二
# 创建三个 AI 岗位对象：
# - AI应用开发工程师：15000，北京
# - Agent开发工程师：13000，深圳
# - RAG开发工程师：12000，杭州
# 分别打印它们的名称、薪资和城市。
class AIJob:
    def __init__(self, name, salary, city):
        self.name = name
        self.salary = salary
        self.city = city
job1 = AIJob("AI应用开发工程师", 15000, "北京")
job2 = AIJob("Agent开发工程师", 13000, "深圳")
job3 = AIJob("RAG开发工程师", 12000, "杭州")
print(job1.name, job1.salary, job1.city)
print(job2.name, job2.salary, job2.city)
print(job3.name, job3.salary, job3.city)
#三、学习实例方法（25分钟）
# 对象不仅可以保存数据，还可以执行操作。
# 练习三
# 给 AIJob 类增加两个方法：
# 1. introduce()：打印岗位信息。
# 2. calculate_yearly_salary(months)：计算年薪并返回结果。
class AIJob:
    def __init__(self, name, salary, city):
        self.name = name
        self.salary = salary
        self.city = city
    def introduce(self):
        print(f"岗位名称：{self.name}")
        print(f"岗位薪资：{self.salary}")
        print(f"工作城市：{self.city}")
    def calculate_yearly_salary(self, months):
        return self.salary * months
job1 = AIJob("AI应用开发工程师", 15000, "北京")
job1.introduce()
print(job1.calculate_yearly_salary(13))
# 四、学习对象属性的修改（15分钟）
# 创建对象后，还可以修改对象的属性。
class AIJob:
    def __init__(self, name, salary, city):
        self.name = name
        self.salary = salary
        self.city = city
job1 = AIJob("AI应用开发工程师", 15000, "北京")
#修改薪资  修改已有属性
job1.salary = 17000
#增加属性  给这个对象增加属性
job1.skills = ["Python", "LLM API", "FastAPI"]
print(job1.salary)
print(job1.skills)

# 五、综合实战：AI岗位管理类（30分钟）
# 今日核心任务
# 今天把前几天学习的知识串联起来。
# 项目要求
# 创建一个 AIJob 类，包含以下内容：
# 类型	名称	功能
# 属性	name	岗位名称
# 属性	salary	月薪
# 属性	city	城市
# 属性	skills	技术要求
# 方法	introduce()	输出岗位信息
# 方法	calculate_yearly_salary()	计算年薪
# 方法	update_salary()	修改薪资
print("综合实战：AI岗位管理类")
class AIJob:
    def __init__(self, name, salary, city, skills):
        self.name = name
        self.salary = salary
        self.city = city
        self.skills = skills
    def introduce(self):
        print(f"岗位名称：{self.name}")
        print(f"岗位薪资：{self.salary}")
        print(f"工作城市：{self.city}")
        print(f"需求技术：{self.skills}")
    def calculate_yearly_salary(self, months):
        return self.salary * months
    def update_salary(self, new_salary):
        self.salary = new_salary
job1 = AIJob("AI应用开发工程师", 15000, "北京", ["Agent", "Python", "LLM API", "FastAPI"])
job1.introduce()
print("年薪：", job1.calculate_yearly_salary(13))
#报错，没有调用update_salary函数，update_salary(17000)
# job1.update_salary
job1.update_salary(17000)
print("薪资：", job1.salary)
