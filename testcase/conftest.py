import pytest
import api.user_api as user_api

#创建学生夹具
@pytest.fixture
def create_fixture():
    response=user_api.creat_stu()
    assert response.status_code==200

    new_stuId=21000108
    print("成功获取stuId")

    yield new_stuId

#删除学生夹具
@pytest.fixture
def delete_fixture():
    new_stuId=21000109
    yield new_stuId
    response=user_api.delete_stu(new_stuId)
    assert response.status_code==200

#更新学生夹具
@pytest.fixture
def update_fixture():
    new_stu=user_api.creat_stu()
    
    new_stu_data='测试用学生账号'

    yield new_stu_data

    response=user_api.delete_stu(21000109)

    assert response.status_code==200