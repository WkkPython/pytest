import requests

###1.方法
url = 'http://116.62.63.211/shop/api.php'

#GET 方法
requests.get(url)
#POST方法
requests.get(url)

#任意方法
requests.request('move',url)


###2.头
method = "post"
url = 'http://116.62.63.211/shop/api.php'

requests.request(
    method,url,
    headers={ #字符串字典
        "1":"1",
        '2':'b'
     }
)

###3.参数
method = "post"
url = 'http://116.62.63.211/shop/api.php'

'''requests.request(
    method,url,
    headers={ #字符串字典
        "1":"1",
        '2':'b'
     }
)'''
resp = requests.request(
    method,url,
    json={                  #data也可以
        'a':1,
        'b':[1,2,3],
        'c':{}
    }

)

#resp  就是响应
print(resp.status_code)#状态码
print(resp.headers)#响应头
print(resp.text)#响应正文
print(resp.json())#响应正文转成JSON

#断言单个内容是否正确
assert resp.status_code == 200
assert '美酒' in resp.text
assert resp.json()['data']['banner_list'][0]['name'] == '美酒'

#断言全部内容

from commons.responses_validator import validator

validator(
    resp,
    status_code=200,
    text='美酒',
    json={
        'data':{
            'banner_list':[{'name':'美酒'}]
        }
    }
)
from commons.extract_utils import extract

var = extract(resp,'json','$..banner_list[0].name')


print(var)