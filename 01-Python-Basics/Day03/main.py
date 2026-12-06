#出现了ImportError导入错误问题，是因为salary.py文件没有保存
try:
    from salary import calculate_salary
    result = calculate_salary(15000, 13)
    print("年薪：", result)
except ImportError:
    print("导入错误！")