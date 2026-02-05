import requests
from bs4 import BeautifulSoup

# 配置信息
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Content-Type": "application/x-www-form-urlencoded",
    "Connection": "keep-alive",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
}

# 代理设置（如果需要可取消注释并修改）
# PROXIES = {
#     "http": "socks5://127.0.0.1:1900",
#     "https": "socks5://127.0.0.1:1900",
# }
PROXIES = None

URL_HOME = "http://221.8.12.251:8081/"
URL_LOGIN_CHECK = "http://221.8.12.251:8081/Manager/ReportMain.aspx"
URL_WORK_RECORD = "http://221.8.12.251:8081/Kq/SourceList.aspx?tech_id=21&Caption=%u8003%u52e4%u539f%u59cb%u5237%u5361%u8bb0%u5f55"

BODY_LOGIN_TEMPLATE = {
    "__VIEWSTATE": "/wEPDwUJNjA1NDYxNTc3ZBgBBR5fX0NvbnRyb2xzUmVxdWlyZVBvc3RCYWNrS2V5X18WAQUGSW1nQnRuQfb86VF+Rd82PrSxF/XrDer/9RNszzsYSYcebXWFt60=",
    "__EVENTVALIDATION": "/wEWBALa4Yv1DAKarebFCwLKw6LdBQKQ0f20ApxntyNceLO8y8z22axwUrKlM2e4vAeRFWG9+CETi5ky",
    "txtcardno": "",
    "txtPass": "",
    "ImgBtn.x": "36",
    "ImgBtn.y": "9",
}

def get_user_session(username, password=None):
    """
    获取用户登录session
    Args:
        username: 用户名
        password: 密码（如果为None，默认使用 username[1:]）
    """
    session = requests.Session()
    if PROXIES:
        session.proxies.update(PROXIES)
    
    try:
        # 第一步：访问首页获取动态的 __VIEWSTATE 和 __EVENTVALIDATION
        resp_page = session.get(url=URL_HOME, headers=HEADERS, timeout=10)
        if resp_page.status_code != 200:
            return resp_page.status_code, session
            
        soup = BeautifulSoup(resp_page.content, "html.parser")
        viewstate = soup.find("input", attrs={"name": "__VIEWSTATE"})
        eventvalidation = soup.find("input", attrs={"name": "__EVENTVALIDATION"})
        
        # 复制并更新登录表单数据
        current_body = BODY_LOGIN_TEMPLATE.copy()
        if viewstate:
            current_body["__VIEWSTATE"] = viewstate["value"]
        if eventvalidation:
            current_body["__EVENTVALIDATION"] = eventvalidation["value"]
            
        current_body["txtcardno"] = username
        # 默认密码逻辑：取用户名的第2位及之后
        current_body["txtPass"] = password if password else username[1:]
        
        # 第二步：发送登录请求
        session.post(url=URL_HOME, headers=HEADERS, data=current_body, timeout=10)
        
        # 第三步：访问目标页面验证
        response = session.get(url=URL_LOGIN_CHECK, timeout=10)
        return response.status_code, session
        
    except Exception as e:
        print(f"Error occurring during login: {e}")
        return 500, session

def get_work_time(user_session):
    data_list = []
    try:
        response = user_session.get(url=URL_WORK_RECORD, timeout=10)
        if response.status_code != 200:
            return []
            
        soup = BeautifulSoup(response.content, "html.parser")
        work_list = soup.find("table", id="WebGridView1")
        
        if not work_list:
            return []
            
        tr_all = work_list.find_all("tr")
        if len(tr_all) == 0:
            return []
            
        for index in range(len(tr_all)):
            if index != 0:
                td_from_row = tr_all[index].find_all("td")
                if len(td_from_row) >= 7:
                    data_list.append(
                        {
                            "工号": td_from_row[0].get_text(strip=True),
                            "姓名": td_from_row[1].get_text(strip=True),
                            "卡号": td_from_row[2].get_text(strip=True),
                            "打卡时间": td_from_row[3].get_text(strip=True),
                            "机号": td_from_row[4].get_text(strip=True),
                            "设备名称": td_from_row[5].get_text(strip=True),
                            "部门": td_from_row[6].get_text(strip=True),
                        }
                    )
        return data_list
    except Exception as e:
        print(f"Error in get_work_time: {e}")
        return []

def fetch_data(username):
    """
    封装的一键获取函数
    """
    if not username:
        return {"error": "Username is required"}
    status, session = get_user_session(username)
    if status == 200:
        return get_work_time(session)
    else:
        return {"error": f"Login failed with status {status}"}
