import pytest
import api.user_api as user_api
from utils.yaml_reader import read_test_data

stu_data=read_test_data("user_data.yaml")['test_get_stuInfo_success']
stu_login=read_test_data("login_data.yaml")['stu_login_data']
tea_login=read_test_data("login_data.yaml")['tea_login_data']
adm_login=read_test_data("login_data.yaml")['adm_login_data']
#根据ID查询学生信息
@pytest.mark.parametrize("case",stu_data)
def test_get_stuInfo_success(case):

    userId=case['studentId']
    expected_status_code=case['expected_status_code']
    
    response=user_api.get_stuInfo(userId)
    
    assert response.status_code==expected_status_code

#分页查询学生
def test_get_paStuInfo_success():
    response=user_api.get_paStuInfo(1,10)

    assert response.status_code==200

#学生登录成功
@pytest.mark.parametrize("case",stu_login)
def test_stu_login_success(case):
    studentId=case['studentId']
    pwd=case['pwd']
    expected_status_code=case['expected_status_code']
    response=user_api.login_stu(studentId,pwd)

    assert response.status_code==expected_status_code
   
#教师登录成功
@pytest.mark.parametrize("case",tea_login)
def test_tea_login_success(case):
    studentId=case['teacherId']
    pwd=case['pwd']
    expected_status_code=case['expected_status_code']
    response=user_api.login_stu(studentId,pwd)

    assert response.status_code==expected_status_code

#管理员登录成功
@pytest.mark.parametrize("case",adm_login)
def test_adm_login_success(case):
    studentId=case['adminId']
    pwd=case['pwd']
    expected_status_code=case['expected_status_code']
    response=user_api.login_stu(studentId,pwd)

    assert response.status_code==expected_status_code


#删除成功
def test_delete_stu(create_fixture):
    studentId=create_fixture

    response=user_api.delete_stu(studentId)

    assert response.status_code==200

#创建成功
def test_create_stu(delete_fixture):
    studentId=delete_fixture

    response=user_api.creat_stu()
    assert response.status_code==200

#更新学生信息
def test_update_stu(update_fixture):
    studentName=update_fixture
    assert studentName=='测试用学生账号'

    response=user_api.update_stu(studentName)
    assert response.status_code==200