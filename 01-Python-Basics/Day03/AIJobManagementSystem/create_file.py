# 1. 项目目录
# 在 Day 3 文件夹中创建：
# Day03/
# ├── main.py
# ├── AI_jobs.json
# └── salary.py
import json
from pathlib import Path
from salary import calculate_salary
#指定文件路径
def create_file(filename):
    #只有文件不存在的时候才创建
    if not Path(filename).exists(): 
        with open(filename, "w", encoding="utf-8") as file:
            file.write("")
#===============================
#创建salary.py和AI_jobs.json文件
current_dir = Path(__file__).parent
main_dir = current_dir / "main.py"
AI_jobs_json_dir = current_dir / "AI_jobs.json"
salary_dir =  current_dir / "salary.py"
create_file(main_dir)
create_file(AI_jobs_json_dir)
create_file(salary_dir)
