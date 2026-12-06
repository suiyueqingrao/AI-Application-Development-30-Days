# 一、学习文件读写（40分钟）
# 学习目标： 能够通过 Python 创建文件、写入内容、读取内容。
#练习一：创建文件并写入内容
with open("AI_notes.txt", "w", encoding = "utf-8") as file:
    file.write("今天开始学习python文件操作！")
#练习二：读取文件内容
#encodind拼写错误，应为encoding 
# with open("AI_notes.txt", "r", encodind = "utf-8") as file:
#     content = file.read()
# print(content)
with open("AI_notes.txt", "r", encoding = "utf-8") as file:
    content = file.read()
print(content)
#练习三：追加内容
with open("AI_notes.txt", "a", encoding = "utf-8") as file:
    file.write("\n今天学习了文件读写。")
with open("AI_notes.txt", "r", encoding = "utf-8") as file:
    content = file.read()
print(content)  

#二、学习 JSON 文件操作（30分钟）
#练习：保存岗位信息
import json
AI_jobs = [
    {
        "name": "AI应用开发工程师",
        "salary": 15000,
        "city": "北京"
    },
    {
        "name": "Agent开发工程师",
        "salary": 12000,
        "city": "上海"
    }
]
#保存数据
with open("AI_jobs.json", "w", encoding="utf-8") as file:
    #把Python数据写入json文件
    # ensure_ascii=False让json文件中的中文正常显示
    # indent=4让json文件格式整齐
    json.dump(AI_jobs, file, ensure_ascii=False, indent=4)
#读取岗位信息
import json
#从json文件读取数据
with open("AI_jobs.json", "r", encoding="utf-8") as file:
    jobs = json.load(file)
print(jobs)

#三、学习异常处理（30分钟）
# 学习目标： 当程序出现错误时，不要直接崩溃，而是能够合理处理。
#编写练习
#练习一：处理除零错误
try:
    number = 10 / 0
except ZeroDivisionError:
    print("不能除以0")
#处理文件不存在
#少写了as file
# try:
#     with open("test.txt", "r", encoding = "utf-8"):
#         content = file.read()
#     print(content)
# except FileNotFoundError:
#     print("文件不存在，请检查文件路径！")
try:
    with open("test.txt", "r", encoding = "utf-8") as file:
        content = file.read()
    print(content)
except FileNotFoundError:
    print("文件不存在，请检查文件路径！")

#练习三：尝试给 JSON 读取增加异常处理。
import json
try:
    with open("AI_jobs.json", "r", encoding = "utf-8") as file:
        content = json.load(file)
    print(content)
except FileNotFoundError:
    print("岗位数据文件不存在！")
except json.JSONDecodeError:
    print("JSON文件格式错误！")

#四、学习模块导入（20分钟）
#学习目标： 知道如何把代码拆分到不同文件中，并在其他文件里调用。
from pathlib import Path
#获取当前Python文件所在的文件夹
# current_dir1 = Path.parent(__file__) 
current_dir1 = Path(__file__) .parent
#指定文件路径
file_path1 = current_dir1 / "main.py"
#创建并写入文件
with open(file_path1, "w", encoding="utf-8") as file:
    file.write("")
#获取当前Python文件所在的文件夹
current_dir2 = Path(__file__).parent
#指定文件路径
file_path2 = current_dir2 / "salary.py"
#创建并写入文件
with open(file_path2, "w", encoding="utf-8") as file:
    file.write("")





