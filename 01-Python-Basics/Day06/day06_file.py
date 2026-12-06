# 任务一：安装 requests并验证安装
import requests
print(requests.__version__)
# 任务二：发送GET请求
url = "https://jsonplaceholder.typicode.com/posts/1"
response = requests.get(url)
print("状态码：", response.status_code)
print("响应内容：", response.json())

#要求：
# 1. 发送 GET 请求。
# 2. 获取 API 返回的状态码。
# 3. 获取 JSON 数据。
# 4. 分别打印文章的 userId、id、title 和 body。、
import requests
url = "https://jsonplaceholder.typicode.com/posts/1"
response = requests.get(url)
data_json = response.json()
print("状态码：", response.status_code)
print("响应内容：", data_json)
print("userId：", data_json["userId"])
print("id：", data_json["id"])
print("title：", data_json["title"])
print("body：", data_json["body"])

#任务三：发送 POST 请求
import requests
url = "https://jsonplaceholder.typicode.com/posts"
new_post = {
    "title": "AI应用开发学习",
    "body": "今天开始学习HTTP和API请求",
    "userId": 1
}
response = requests.post(url, json=new_post)
print("状态码", response.status_code)
print("响应内容：", response.json())

# 要求：
# 1. 使用 requests.post() 发送数据。
# 2. 使用 json= 传递 Python 字典。
# 3. 获取响应状态码。
# 4. 打印服务器返回的数据。
# 注意：JSONPlaceholder 是模拟测试 API，POST 返回成功结果不代表数据真正永久保存。
import requests
url = "https://jsonplaceholder.typicode.com/posts"
data_json = {
    "title": "Python学习",
    "body": "今天学习HTTP和API请求",
    "userId": 1
}
response = requests.post(url, json=data_json)
print("状态码：", response.status_code)
print("数据：", response.json())

# 任务四：综合练习
# 编写一个简单的 API 查询程序：

# 项目名称：AI 岗位 API 查询器

# 要求：
# 1. 输入岗位 ID。
# 2. 使用 GET 请求查询对应的数据。
# 3. 打印岗位的标题和内容。
# 4. 如果请求失败，打印错误信息。
# 5. 使用 try-except 处理网络异常。
import requests
url = "https://jsonplaceholder.typicode.com/posts"
AI_jobs = [
    {
        "job_id": 1,
        "title": "AI应用开发工程师",
        "body": "负责开发AI应用，熟悉Python、LLM和API",
        "salary": 15000,
        "city": "北京",
        "skills": [
            "Python",
            "LLM API"
        ]
    },
    {
        "job_id": 2,
        "title": "Agent开发工程师",
        "body": "负责AI Agent 智能体应用开发，设计任务规划和工具调用流程，需要掌握Python、LLM、LangChain和Agent开发框架",
        "salary": 13000,
        "city": "深圳",
        "skills": [
            "Python",
            "Agent"
        ]
    },
    {
        "job_id": 3,
        "title": "RAG开发工程师",
        "body":"负责RAG知识库系统库开发，实现文档解释、向量开化、知识检索和增强生成，需要掌握python、Embedding、向量数据库和LLM",
        "salary": 12000,
        "city": "杭州",
        "skills": [
            "Python",
            "RAG"
        ]
    }
]
response = requests.post(url, json=AI_jobs)
AI_jobs_json = response.json()
post_id = AI_jobs_json["id"]
print(AI_jobs_json)
print(post_id)
#少了写f
# get_url = "https://jsonplaceholder.typicode.com/posts/{post_id}?"
#因为POST提交到浏览器的数据没有真正保存，无法用GET查询到数据，那我直接用POST返回的数据
# get_url = f"https://jsonplaceholder.typicode.com/posts/{post_id}?"
# get_response = requests.get(get_url)
# print(get_response.json())
# while True:
#     try:
#         job_id = int(input("请输入岗位ID，输入0退出系统："))
#     except ValueError:
#         print("输入整数数据错误！！")
#     for job in AI_jobs_json:
#         if job["job_id"] == job_id:
            
#             print("打印岗位标题：", job["title"])
#             print("打印岗位内容：", job["body"])
#         elif job_id == 0:
#             print("退出系统！")
#             break
#         else:
#             print("输入错误，请重新输入！！")

while True:
    try:
        job_id = int(input("请输入岗位ID，输入0退出系统："))
    except ValueError:
        print("输入整数数据错误，请重新输入！！")
        continue
    if job_id == 0:
        print("退出系统！")
        break
    found = False
    for key, value in AI_jobs_json.items():
        if isinstance(value, dict) and value.get("job_id") == job_id:
            print("打印岗位标题：", value["title"])
            print("打印岗位内容：", value["body"])
            found = True
    if not found:
        print("输入错误，请重新输入!!")

#Get查询JSONPlaceholder数据
import requests
while True:
    try:
        job_id = int(input("请输入岗位ID（1-100），输入0退出："))
    except ValueError:
        print("输入错误，请输入整数！")
        continue
    if job_id == 0:
        print("退出系统！")
        break
    url = f"https://jsonplaceholder.typicode.com/posts/{job_id}"
    try:
        #设置网络请求的超时时间为10秒
        response = requests.get(url, timeout=10)
        #检查HTTP请求的状态码，如果请求出现HTTP错误，就主动抛出异常
        response.raise_for_status()
        get_data = response.json()
        if not get_data:
            print("没有查询到对应数据！")
            continue
        print("文章标题：", get_data["title"])
        print("文章内容：", get_data["body"])
    #requests库所有异常的“总父类”，用它一个except，能一次性兜住网络请求过程中出现的大部分错误，不用逐个写
    except requests.exceptions.RequestException as e:
        print("网络请求失败：", e)

        