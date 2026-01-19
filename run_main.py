import os
import sys

from aaf.core.run import run_cases_by_allure, start_http_server

# 工程目录
project_path = os.path.dirname(os.path.realpath(__file__))
if not project_path in sys.path:
    sys.path.insert(0, project_path)
from env.env_conf import EVN_PARAMS as ENV


def run():
    # 报告存放目录
    report_path = ENV['log_config']['task_log_path']
    report_name = ENV['log_config']['task_log_name']
    report_http_server = ENV['log_config']['report_http_server']
    case_mark = ENV['case_mark']
    execute_folder = ENV['execute_folder']
    target_folder = ENV['target_folder']
    fail_reruns = ENV['fail_reruns']
    run_cases_by_allure(project_path, report_path, report_name, case_mark, ENV, execute_folder, target_folder,
                        fail_reruns=fail_reruns)
    # 如果是离线访问
    # 谷歌浏览器添加 --disable-web-security --user-data-dir=D:\pythonproject\test\cases\allure-report
    # Firefox 浏览器的地址栏输入 about:config 并回车，点击 “接受风险并继续”。
    # 在搜索框中输入 security.fileuri.strict_origin_policy，将其值从 true 改为 false。
    # 关闭并重新启动 Firefox 浏览器，尝试打开报告
    if report_http_server == True:
        start_http_server()


if __name__ == '__main__':
    run()
