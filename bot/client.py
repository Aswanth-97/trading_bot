from  binance.client import Client
from config import  API_KEY,SECRET_KEY,BASE_URL
from bot.logging_config import logger
from binance.exceptions import BinanceAPIException


class binanceClient:

  def __init__(self):
    self.client=Client(API_KEY,SECRET_KEY,testnet=True)

    self.client.FUTURES_URL = f"{BASE_URL}/fapi"

  def ping(self):
    return self.client.ping()
  
  def time_res(self):
    return self.client.get_server_time()
  
  def create_order(self,**kwargs):

    try:    
      logger.info(f"Order Request: {kwargs}")
      response=self.client.futures_create_order(**kwargs)
      logger.info(f"Order Response: {kwargs}")
      return response
    except BinanceAPIException as e:
        logger.error(f"Binance Error: {e}")
        raise






