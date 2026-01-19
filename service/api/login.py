from aaf.core.request.httpRequests import Method
from service.api.common import md5_password


def verify_code(obj):
    url_verifyCode = obj.user_config['mssp_root_url'] + '/sso/sso/VerifyImage?r=0.7023878539362209&clientId=123'
    res = obj.http_client.request(url_verifyCode, method=Method.GET)
    return res['result'].content


def login_web(obj, login_user=None, password=None):
    if not login_user:
        login_user = obj.user_config.get('login_user')
        password = obj.user_config['login_password']
    password_md5 = md5_password(password)
    url_login = obj.user_config['mssp_root_url'] + '/sso/Sso/Login'
    data = {
        "loginName": login_user,
        "loginType": 6,
        "password": password_md5,
        "systemType": 4,
        "clientId": "123",
        "ipAddress": "10.10.0.47",
        "verifyCode": "@#$@#$@#$6789..123"
    }
    obj.http_client.update_headers({"Content-Type": "application/json"})
    res = obj.http_client.request(url_login, data=data, method=Method.POST)
    return res['result']
