import unittest

import allure
import pytest
import os
from aaf.core.base import BaseCase, RequestObject
from parameterized import parameterized


@pytest.fixture
def sample_data():
    print('前置')
    yield [1, 2, 3]
    print('后置')


@allure.feature("pytest示例功能")
@allure.story("pytest示例故事")
def test_case_001(sample_data):
    with allure.step("测试步骤"):
        pass


@pytest.fixture(scope='class')
def class_setup_teardown():
    # 前置操作
    print("测试类前置操作开始")
    yield
    # 后置操作
    print("测试类后置操作开始")


@allure.feature("pytest示例功能")
@allure.story("pytest示例故事")
class Test_py:
    @pytest.mark.regression
    def test_case_001(self, class_setup_teardown):
        with allure.step("测试步骤"):
            pass


class Example(BaseCase):
    """示例标题"""

    @classmethod
    def beforeClass(cls):
        """类前置步骤"""
        with allure.step("class前置条件"):
            pass

    @classmethod
    def afterClass(cls):
        """类后置步骤"""
        with allure.step("class后置条件"):
            pass

    def before(self):
        """case前置步骤"""
        with allure.step("case前置条件"):
            pass

    def after(self):
        """case后置步骤 """
        with allure.step("case后置条件"):
            pass

    @pytest.mark.smoke
    @allure.title("测试caca标题")
    def test_case_001(self):
        """测试步骤"""
        with allure.step("测试步骤"):
            pass
