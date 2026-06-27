import requests
import multiprocessing
import json 
from bs4 import BeautifulSoup
import fake_useragent
# def get_js(sp):
#     block = sp.find('div', id = 'javascript_check').find_all('span')[-1].text
#     print(f'JS : {block}')

# def get_cookie(sp) :
#     block = sp.find('div', id = 'cookie_check').find_all('span')[-1].text
#     print(f'Cookie : {block}')

# def get_user_agent (sp) :
#     block = sp.find('div', id='user_agent').text
#     print(block)


# # def get_cookie(sp):

# def main():
#     user = fake_useragent.FakeUserAgent().random
#     headers= { 
#         "User-Agent" : user,
#     }
#     with open ('config.json') as file : 
#         config = json.load(file)

#     print(config)

#     req = requests.get('https://browser-info.ru',headers=headers)
#     soup = BeautifulSoup(req.text, 'lxml')
#     print(soup)
#     get_js(soup)
#     get_cookie(soup)
#     get_user_agent(soup)


# if __name__  == '__main__' : 
#     main()
def handler(proxy):
    url = "https://icanhazip.com/"
    proxies = {
        'http': f'http://{proxy}',
        'https': f'http://{proxy}',
    }
    try:
        responce = requests.get(url, proxies=proxies, timeout=2).text
        print(f'IP: {responce}')
    except:
       return
       

# чистка прокси
with open("proxy.txt") as file:
    proxy_base = ''.join(file.readlines()).strip().split('\n')
    print(proxy_base)

if __name__ == '__main__':
    with multiprocessing.Pool(multiprocessing.cpu_count()) as process:
     process.map(handler, proxy_base)