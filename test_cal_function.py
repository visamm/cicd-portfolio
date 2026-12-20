import pytest

def test_cal_stock_amount():
    from cal_function import cal_stock_amount
    assert cal_stock_amount(350, 200) == 70000


def test_cal_HK_stock_amount(price, quantity):
    from cal_function import cal_HK_stock_amount
    assert cal_HK_stock_amount(62.5, 1000) == 62570.4375

    