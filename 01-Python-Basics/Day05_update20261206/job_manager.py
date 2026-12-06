from pathlib import Path
import json
from ai_job import *
class JobManagementSystem:
    def __init__(self, AI_jobs):
        self.AI_jobs = AI_jobs
    #列表AIJob对象转换为列表字典
    def to_dict_list(self):
        #to_dict函数没有加()
        #  return [job.to_dict for job in self.AI_jobs]
         return [job.to_dict() for job in self.AI_jobs]
    #添加新的 AI 岗位
    def add_job(self, new_job):
        try:
            self.AI_jobs.append(new_job)
            print("已添加成功")
        except AttributeError:
            print("属性错误！！")
    #展示所有岗位
    # def show_jobs(self):
    #     n = 1
    #     for job in self.AI_jobs:
    #         print(n)
    #         job.introduce()
    #         n = n + 1
    #用enumerate来简化程序
    def show_jobs(self):
        try:
            for n, job in enumerate(self.AI_jobs, start=1):
                print(n)
                job.introduce()
        except TypeError:
            print("类型错误！！")
    #根据岗位名称查询
    def search_job(self, name):
        for job in self.AI_jobs:
            if job.name == name:
                print("岗位存在")
                job.introduce()
                return job
        print("岗位不存在")
        return None
    #修改指定岗位薪资
    # def update_job(self, name, salary):

    #     for job in self.AI_jobs:
    #          if job.name == name:     
    #             job.salary = salary
    #             print("岗位存在")
    #             job.introduce()
    #             return job
    #     print("岗位不存在")
    #     return None
    #调用update_salary(self, new_salary)
    def update_job(self, name, salary):
        for job in self.AI_jobs:
             if job.name == name:     
                job.update_salary(salary)
                print("岗位存在")
                job.introduce()
                return job
        print("岗位不存在")
        return None
    #删除指定岗位
    # def delete_job(self, name):
    #     flag = False
    #     #一边遍历一边删除会出现跳过索引的问题
    #     # for job in self.AI_jobs:
    #     #      if job.name == name:
    #     #           flag = True
    #     #           print("岗位存在")
    #     #           self.AI_jobs.remove(job)
    #     #           print(name, "已删除")
    #     new_AI_jobs = []
    #     for job in self.AI_jobs:
    #         if job.name == name:
    #             flag = True
    #             print("岗位存在")
    #             print(name, "已删除")
    #         else:
    #             new_AI_jobs.append(job)
    #     self.AI_jobs = new_AI_jobs
    #     if flag == False:
    #         print("岗位不存在")
    #删除指定岗位
    def delete_job(self, name):
        #记录删除前的岗位数量
        old_count = len(self.AI_jobs)
        #保留岗位不等于name的岗位
        #self_AI_jobs写错了，应该为self.AI_jobs，不是一个新的变量名，而是对象的属性
        # self_AI_jobs = [job for job in self.AI_jobs if job.name != name]
        #他会创建一个新列表，再让self.AI_jobs指向新列表
        # self.AI_jobs = [job for job in self.AI_jobs if job.name != name]
        self.AI_jobs[:] = [job for job in self.AI_jobs if job.name != name]
        #记录删除了多少个岗位
        delete_count = old_count - len(self.AI_jobs)
        if delete_count > 0:
            print(f"成功删除了{delete_count}个岗位")
        else:
            print("岗位不存在")

    # 1. 使用 json.dump() 保存岗位数据。
    # 3. 使用 ensure_ascii=False 保留中文。
    # load_jobs()：负责读取 JSON，并将字典转换成 AIJob 对象。
    # 2. 使用 json.load() 读取岗位数据。    
    # 没有把self参数加去报错    
    # def load_jobs(filePath):
    def load_jobs(self, filePath):
        try:
            with open(filePath, "r", encoding = "utf-8") as file:
                job_data = json.load(file)
            # print(job_data)
            #用字典 `job_data` 里面所有键值对，展开成参数传给 AIJob 这个类 / 函数，创建一个任务对象
            #报错，因为job_data是列表字典，我是要把每个字典创建为AIJob类
            # return [AIJob(**job_data) for job in job_data]
                    # jobs_list = [AIJob(**job) for job in job_data]拆解为for循环
            # jobs_list = []
            # for job in job_data:
            #     job_opt = AIJob(**job)
            #     jobs_list.append(job_opt)
            # print([AIJob(**job) for job in job_data])
            return [AIJob(**job) for job in job_data]
        #文件不存在的时候返回空列表
        except FileNotFoundError:
            print("文件不存在！！")
            return []
        except UnboundLocalError:
            print("局部变量未绑定错误！！")
        except json.JSONDecodeError:
            print("JSON文件格式错误！！")
    # save_jobs()：负责将 AIJob 对象转换成字典，并保存到 JSON。
    # 没有把self参数加去报错    
    # def save_jobs(filePath, job_list_obs):
    #异常处理放在函数的内部
    # try:
    #     def save_jobs(self, filePath, job_list_obs):
    #         with open(filePath, "w", encoding="utf-8") as file:
    #             #AIJob对象转换成字典
    #             job_data = job_list_obs.to_dict_list()
    #             # print(job_data)
    #             #把岗位数据保存到JSON文件中
    #             json.dump(job_data, file, ensure_ascii=False, indent=4)
    # except FileNotFoundError:
    #     print("文件不存在！！")
    def save_jobs(self, filePath, job_list_obs):
        try:
            with open(filePath, "w", encoding="utf-8") as file:
                #AIJob对象转换成字典
                job_data = job_list_obs.to_dict_list()
                # print(job_data)
                #把岗位数据保存到JSON文件中
                json.dump(job_data, file, ensure_ascii=False, indent=4)
        except FileNotFoundError:
            print("文件不存在！！")