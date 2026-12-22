import pytest
import requests
import json
from pydantic import BaseModel, ValidationError, StrictInt, StrictStr

def test_cal_stock_amount():
    from cal_function import cal_stock_amount
    assert cal_stock_amount(350, 200) == 70000


def test_cal_HK_stock_amount():
    from cal_function import cal_HK_stock_amount
    assert cal_HK_stock_amount(62.5, 1000) == 62570.4375

def test_get_polymarket_event():
    url = "https://gamma-api.polymarket.com/events/68543"
    response = requests.request("GET", url)
    #print(response.text)
    print(json.dumps(response.json(), indent=4))
    assert response.status_code == 200
    assert response.json()["ticker"] == "openai-ipo-by"

class test_PolymarketEvent(BaseModel):
    active: int
    closed: bool
    archived: bool
    liquidity: float
    volume: float
    commentCount: int #int 
def test_get_polymarket_event_data():
    url = "https://gamma-api.polymarket.com/events/68543"
    response = requests.request("GET", url)
    print(json.dumps(response.json(), indent=4))
    assert response.status_code == 200
    test_PolymarketEvent(**response.json())    
    