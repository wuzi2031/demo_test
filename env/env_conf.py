"""
@author: wuzhiming
@desc:
"""
import os
import configparser
import time
from aaf.util.common.stringtool import str_to_bool
import yaml

project_name = os.path.basename(os.path.split(os.path.abspath(os.path.dirname(__file__)))[0])
project_root_path = os.path.abspath(os.path.dirname(__file__)).split(project_name)[0] + project_name
config_setting = configparser.ConfigParser()
setting_ini = os.path.join(project_root_path, 'env_setting.ini')
config_setting.read(setting_ini, encoding='utf-8')
config_env = config_setting['ENV']['environment']
config_file = 'dev_config.yaml'
if config_env != 'dev':
    config_file = 'pro_config.yaml'
conf_yaml_file = os.path.join(project_root_path, 'config', config_file)

# 读取 YAML 文件
with open(conf_yaml_file, 'r', encoding='utf-8') as f:
    yaml_config = yaml.safe_load(f)
fail_reruns = 1
report_path = yaml_config['TEST_REPORT']['report_path']
print('xxx',yaml_config['EXECUTION_PARAMETERS']['execute_folder'])
print('xxx',yaml_config['EXECUTION_PARAMETERS'])
# 配置环境参数
EVN_PARAMS = {
    # 报告存放目录
    'log_config': {
        'output_before_log': True,
        'output_success_log': True,
        'task_time': time.strftime('%Y_%m_%d_%H_%M_%S', time.localtime()),
        'task_log_path': report_path,
        'task_log_name': yaml_config['TEST_REPORT']['report_name'],
        'log_level': yaml_config['TEST_REPORT']['log_level'],
        'report_http_server': yaml_config['TEST_REPORT']['report_http_server']
    },
    'env_clear': str_to_bool(yaml_config['EXECUTION_PARAMETERS']['env_clear']),
    'case_mark': yaml_config['EXECUTION_PARAMETERS']['case_mark'],
    'execute_folder': yaml_config['EXECUTION_PARAMETERS']['execute_folder'],
    'target_folder': yaml_config['EXECUTION_PARAMETERS']['target_folder'],
    'fail_reruns': fail_reruns,
    # 数据库配置
    'data_bases': {},
    # 用户配置，动态生成
    'user_config': {}
}

# 遍历 DATABASES 下的各项，动态生成 data_bases 字典
for db_key, db_config in yaml_config['DATABASES'].items():
    EVN_PARAMS['data_bases'][db_key] = {
        'engine': db_config['engine'],
        'database': db_config['database'],
        'user': db_config['user'],
        'password': db_config['password'],
        'host': db_config['host'],
        'port': db_config['port']
    }

# 动态生成 user_config 部分
for key, value in yaml_config['USER_CONFIGURE'].items():
    EVN_PARAMS['user_config'][key] = value
print(EVN_PARAMS)