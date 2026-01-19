import allure
from aaf.core.base import BaseCase
from service.api.login import verify_code, login_web
from service.api.common import create_http_client, close_http_client
from aaf.util.common.tcp_client import TCPClient
from aaf.util.common.websocket_client import WebSocketClient


@allure.feature("api示例功能")
@allure.story("api示例故事")
class TestExample(BaseCase):

    def before(self):
        with allure.step("初始化http"):
            self.http = create_http_client(self)

    def after(self):
        with allure.step("关闭http"):
            close_http_client(self)

    @allure.title("测试登录")
    def test_api(self):
        verify_code(self)
        res = login_web(self)
        print('statusCode:', res['statusCode'])
        print('tempCode:', res['content']['tempCode'])

    @allure.title("测试tcp")
    def test_tcp(self):
        mes = 'a50908986202412061121f374754512d414543323533316200040000112f0403e8000000000111300103e8000000000211310209c4000000000311030303e800000000'
        with TCPClient('192.168.50.16', 5018, 10) as client_with:
            if client_with.client_socket:
                client_with.send_message(mes)
                response_with = client_with.receive_message()
                if response_with:
                    print(f"返回的响应数据 (with): {response_with}")

    def test_websocket(self):
        url = "wss://192.168.50.16:5000/RealtimeMonitor"
        message = "Hello, WebSocket Server!"
        with WebSocketClient(url, 10) as client_with:
            if client_with.ws:
                client_with.send_message(message)
                response_with = client_with.receive_message()
                if response_with:
                    print(f"返回的响应数据 (with): {response_with}")
