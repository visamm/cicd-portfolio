def cal_stock_amount(price, quantity):
    x = price
    y = quantity
    return (x*y)


cal_stock_amount(350, 200)    

def cal_HK_stock_amount(price, quantity):
    order_amount = price * quantity
    stamp_duty = 0.001 * order_amount
    hkex_trading_fee = 0.0000565 * order_amount
    ccass_settlement_fee = 0.000042 * order_amount
    sfc_transaction_levy = 0.000027 * order_amount
    afrc_transaction_levy = 0.0000015 * order_amount
    total_fees = stamp_duty + hkex_trading_fee + ccass_settlement_fee + sfc_transaction_levy + afrc_transaction_levy
    total_amount = order_amount + total_fees
    return total_amount
cal_HK_stock_amount(62.5, 1000)