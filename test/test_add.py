import pytest

import csv

def read_csv(path):
    f = open(path)

    reader = csv.reader(f)

    return list(reader)[1:]


def add(a,b):
    return a+b



class TestAdd:

    @pytest.mark.skip
    @pytest.mark.api
    def test_int(self):
        res = add(1,3)
        assert res == 4

    @pytest.mark.skipif(1==2,reason="不想做")
    @pytest.mark.web
    def test_str(self):
        res = add("1","3")
        assert res == "13"

    @pytest.mark.xfail
    @pytest.mark.pay
    def test_list(self):
        res = add([1],[2,3,4])
        assert res == [1,2,3,4]

    @pytest.mark.xfail
    @pytest.mark.pay
    def test_list_(self):
        res = add([1], [2, 3, 4])
        assert res != [1, 2, 3, 4]

    @pytest.mark.ddt
    @pytest.mark.parametrize("a,b,c",
              read_csv("data.csv")
                             )
    def test_ddt(self,a,b,c):
        res = add(int(a),int(b))

        assert res == int(c)
#
#def test_input():

 #   a = input("请输入手机号")
#
#

def test_print():

    a = print("123")
