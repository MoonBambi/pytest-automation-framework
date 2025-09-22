import requests
from config.config import config

#根据ID查询学生信息
def get_stuInfo(studentId):

    baseUrl=config.get_baseUrl()
    url=f"{baseUrl}/student/{studentId}"

    response=requests.get(url)
    print("正在请求"+str(url)+"\n")

    return response

#分页查询学生信息
def get_paStuInfo(page,size):

    baseUrl=config.get_baseUrl()
    url=f"{baseUrl}//students/{page}/{size}"

    response=requests.get(url)
    print("正在请求"+str(url)+"\n")

    return response

#学生登录
def login_stu(studentId,pwd):
    baseUrl=config.get_baseUrl()
    url=f"{baseUrl}/login"

    headers={
        "Content-Type":"application/json"
    }
    json={
        "studentId":studentId,
        "pwd":pwd
    }

    print("正在请求"+str(url)+"\n")
    response=requests.post(url=url,json=json,headers=headers)

    return response

#教师登录
def login_tea():
    baseUrl=config.get_baseUrl()
    url=f"{baseUrl}/login"

    headers={
        "Content-Type":"application/json"
    }
    json={
        "teacherId":20081001,
        "pwd":123456
    }

    print("正在请求"+str(url)+"\n")
    response=requests.post(url=url,json=json,headers=headers)

    return response

#管理员登录
def login_adm():
    baseUrl=config.get_baseUrl()
    url=f"{baseUrl}/login"

    headers={
        "Content-Type":"application/json"
    }
    json={
        "adminId":20081001,
        "pwd":123456
    }

    print("正在请求"+str(url)+"\n")
    response=requests.post(url=url,json=json,headers=headers)

    return response

#创建学生账号
def creat_stu():
    baseUrl=config.get_baseUrl()
    url=f"{baseUrl}/student"

    headers={
        "Content-Type":"application/json"
    }
    json={
        "studentName":"测试用学生账号",
        "pwd":123456
    }
    response=requests.post(url=url,headers=headers,json=json)

    return response

#删除学生账号
def delete_stu(studentId):
    baseUrl=config.get_baseUrl()
    url=f"{baseUrl}/student/{studentId}"

    response=requests.delete(url=url)

    return response

#更新学生信息
def update_stu(studentName):
    baseUrl=config.get_baseUrl()
    url=f"{baseUrl}/student"

    headers={
        'Content-Type':'application/json'
    }
    json={
        'studentName':studentName
    }

    response=requests.put(url=url,json=json,headers=headers)

    return response