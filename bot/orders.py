from bot.client import binanceClient

class OrderService:
  def __init__(self):
    self.client = binanceClient()
  
  def market_order(self,symbol,side,quantity):
    return self.client.create_order(symbol=symbol,side=side,type="MARKET",quantity=quantity)
  
  def limit_order(self,symbol,side,quantity,price):
    return self.client.create_order(symbol=symbol,side=side,type="LIMIT",quantity=quantity,price=price,timeInForce="GTC")