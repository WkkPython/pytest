import pytest
import os


pytest.main()

#执行命令
os.system(f"allure generate temps -o report-c --clean")
