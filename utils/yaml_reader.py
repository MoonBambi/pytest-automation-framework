import os
import yaml

def read_test_data(file_name):

    # 获取当前文件的绝对路径
    current_path = os.path.dirname(os.path.abspath(__file__))
    # 拼接出数据文件的完整路径
    file_path = os.path.join(current_path, '..', 'data', file_name)

    with open(file_path,'r',encoding='utf-8')as f:
        return yaml.safe_load(f)