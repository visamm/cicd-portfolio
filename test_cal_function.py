import pytest

def test_cal_stock_amount():
    from cal_function import cal_stock_amount
    assert cal_stock_amount(350, 200) == 70000