import allure
import pytest
import os
from aaf.core.base import BaseCase
from aaf.core.db.mysql.op import Executor
from aaf.core.db.redis.op import OPRedis
from aaf.core.db.mongo.op import OPMongo


@allure.feature("db示例功能")
@allure.story("db示例故事")
class TestExample(BaseCase):
    @classmethod
    def beforeClass(cls):
        with allure.step("class前置条件"):
            pass

    def before(self):
        with allure.step("前置条件"):
            pass

    @allure.title("测试mysql")
    def test_mysql(self):
        mysql_executor = Executor(self, 'iot_base')
        ls = mysql_executor.execute("select * from basedevice WHERE id=%s OR id=%s", (3, 4), return_one=False)
        print(ls)
        mysql_executor.close()
        self.log.info('test_mysql')

    @allure.title("测试redis")
    def test_redis(self):
        opr = OPRedis(self, 0)
        opr.set('weight:auth_name:two', '哈')
        res = opr.get('weight:auth_name:two')
        print(res)
        opr.close()
        self.log.info('test_redis')

    @allure.title("测试mongo")
    def test_mongodb(self):
        opr = OPMongo(self, 'DeviceData')
        re = opr.query_collection('DeviceData')
        print(re)
        re = opr.execute('find_one')
        print(re)
        opr.close()
        self.log.info('test_mongodb')
