import allure
import pytest

@allure.epic('自动化测试')
@allure.feature('pytest框架')
@allure.story('mark标记和筛选')
@allure.title('实现筛选的用例')
@pytest.mark.ut

def test_a():
    pass

@allure.epic('自动化测试')
@allure.feature('pytest框架')
@allure.story('fixture前置和后置')
@allure.title('使用fixture的用例')
@pytest.mark.ut

def test_b():
    pass


