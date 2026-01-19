import pytest
import unittest


def pytest_addoption(parser):
    parser.addoption(
        "--test-param",
        action="store",
        default=None,
        help="Pass a parameter to unittest cases"
    )


def pytest_configure(config):
    # 注册 smoke 标记
    config.addinivalue_line("markers", "smoke: 这是冒烟测试标记")
    # 注册 regression 标记
    config.addinivalue_line("markers", "regression: 这是回归测试标记")
    # 注册 integration 标记
    config.addinivalue_line("markers", "integration: 这是集成测试标记")


@pytest.fixture
def test_param(request):
    return request.config.getoption("--test-param")


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_setup(item):
    if isinstance(item, pytest.Function):
        test_param = item.config.option.test_param
        eval_test_param = eval(test_param)
        if item.cls:
            if isinstance(item.cls, unittest.TestCase):
                item.cls.pyparam = eval_test_param
            else:
                if 'data_bases' in eval_test_param.keys():
                    item.cls.data_bases = eval_test_param['data_bases']
                if 'user_config' in eval_test_param.keys():
                    item.cls.user_config = eval_test_param['user_config']
                if 'extra_info' in eval_test_param.keys():
                    item.cls.extra_info = eval_test_param['extra_info']
    outcome = yield
