#任务2：实现岗位管理功能（35分钟）
class AIJob:
    #初始化AIJob类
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
    def to_dict(self):
         return{
              "name": self.name,
              "salary": self.salary,
              "city": self.city,
              "skills": self.skills
         }