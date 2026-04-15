from datetime import datetime
from selenium import webdriver

import pytest


@pytest.fixture(scope="session")
def ff():
    print('我也是fixture，但是被fixture使用')



@pytest.fixture(autouse=True,scope="session")
def f(ff):


    print(datetime.now(), '用例开始执行')
    #前置操作
    yield  123#开始执行用例
    #后置操作
    print(datetime.now(), '用例执行完毕')

    #从python的语法来看、函数中可以有很多  yield


'''@pytest.fixture()
def selenium():
    d = webdriver.Chrome()
    yield  d
    d.quit()'''

