import allure
import pytest
import os
from aaf.core.base import RequestObject


@pytest.fixture(scope='session')
def session_fixture():
    print("Session fixture setup")
    yield
    print("Session fixture teardown")


@pytest.fixture(scope='module')
def module_fixture():
    print("Module fixture setup")
    yield
    print("Module fixture teardown")


@pytest.fixture(scope='class')
def class_fixture():
    print("Class fixture setup")
    yield
    print("Class fixture teardown")


@pytest.fixture(scope='function')
def function_fixture():
    print("Function fixture setup")
    yield
    print("Function fixture teardown")


@allure.feature("fixture示例功能")
@allure.story("fixture示例故事")
def test_function1(request, session_fixture, module_fixture, function_fixture):
    obj = RequestObject(request)
    print('环境信息test_function1', obj.dadata_bases)
    print("Running test_function1")


@allure.feature("fixture示例功能")
@allure.story("fixture示例故事")
class TestClass:
    def test_method1(self, session_fixture, module_fixture, class_fixture, function_fixture):
        print("Running test_method1 in TestClass")
        print('环境信息TestClass', self.data_bases)

    def test_method2(self, session_fixture, module_fixture, class_fixture, function_fixture):
        print("Running test_method2 in TestClass")
        allure.attach(str(self.data_bases))
