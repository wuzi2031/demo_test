import unittest

import allure
import pytest
import os
from aaf.core.base import BaseCase, RequestObject
from parameterized import parameterized


def divide(a, b):
    if b == 0:
        raise ValueError("除数不能为零")
    return a / b


@allure.feature("unittest示例功能")
@allure.story("unittest示例故事")
class TestExample(BaseCase):
    @classmethod
    def beforeClass(cls):
        with allure.step("class前置条件"):
            pass

    def before(self):
        with allure.step("前置条件"):
            pass

    @pytest.mark.smoke
    # @pytest.mark.flaky(reruns=3)
    @allure.title("测试加法")
    def test_addition(self):
        allure.attach('环境信息', str(self.data_bases))
        with allure.step("执行加法操作"):
            result = 2 + 3
        with allure.step("验证结果"):
            self.assertEqual(result, 4)

    @pytest.mark.regression
    @allure.title("测试加法失败")
    def test_addition_not(self):
        with allure.step("执行加法操作"):
            result = 2 + 3
        with allure.step("验证结果not"):
            self.assertNotEqual(result, 5)

    # 参数化测试示例
    @parameterized.expand([
        (2, 3, 6),
        (4, 5, 20),
        (10, 2, 5)
    ])
    @pytest.mark.smoke
    def test_divide(self, a, b, expected):
        result = divide(a, b)
        assert result == expected

    def after(self):
        with allure.step("后置条件条件"):
            pass

    @classmethod
    def afterClass(cls):
        with allure.step("class后置条件"):
            pass


@allure.feature("unittest示例功能")
@allure.story("unittest示例故事")
class TestExample1(BaseCase):
    @classmethod
    def beforeClass(cls):
        with allure.step("class前置条件"):
            pass

    def before(self):
        with allure.step("前置条件"):
            pass

    @pytest.mark.smoke
    def test_addition1(self):
        with allure.step("执行加法操作"):
            result = 2 + 3
        with allure.step("验证结果"):
            self.assertEqual(result, 5)

    @unittest.skip(reason="此测试暂时跳过")
    def test_addition_not1(self):
        with allure.step("执行加法操作"):
            result = 2 + 3
        with allure.step("验证结果not"):
            self.assertNotEqual(result, 5)

    def after(self):
        with allure.step("后置条件条件"):
            pass

    @classmethod
    def afterClass(cls):
        with allure.step("class后置条件"):
            pass


def add(a, b):
    return a + b


# 定义一个 fixture
@pytest.fixture
def sample_data():
    print('前置')
    yield [1, 2, 3]
    print('后置')


#
#
@pytest.mark.regression
@allure.feature("pytest示例功能")
@allure.story("pytest示例故事")
def test_addition2(request, sample_data):
    obj = RequestObject(request)
    allure.attach('环境信息', str(obj.dadata_bases), str(sample_data))
    with allure.step("执行加法操作"):
        result = add(2, 3)
    with allure.step("验证结果"):
        assert result == 5


@pytest.fixture(scope='class')
def class_setup_teardown():
    # 前置操作
    print("测试类前置操作开始")
    yield
    # 后置操作
    print("测试类后置操作开始")


@pytest.mark.regression
@allure.feature("pytest示例功能")
@allure.story("pytest示例故事")
class Test_py:
    @pytest.mark.regression
    def test_addition3(self, class_setup_teardown):
        allure.attach('环境信息', str(self.data_bases))
        with allure.step("执行加法操作"):
            result = add(2, 3)
        with allure.step("验证结果"):
            assert result == 5
