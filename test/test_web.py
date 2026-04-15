import time

import pytest


@pytest.mark.web

def test_web(selenium):
    pass

    selenium.get("https://www.baidu.com")
  #  print(selenium.url)
    print(selenium.title)

    #元素定位，元素交互
    #截图，文件上传
    time.sleep(2)