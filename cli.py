import argparse
from binance.exceptions import BinanceAPIException
from bot.orders import OrderService
from bot.validators import *

parser =argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")

parser.add_argument("--symbol",required=True)
parser.add_argument("--side",required=True,choices=["BUY","SELL"])
parser.add_argument("--quantity",type=float,required=True)
parser.add_argument("--type",required=True,choices=["MARKET","LIMIT"])
parser.add_argument("--price" ,type=float)

args=parser.parse_args()

def main():
    validate_price(args.type,args.price)
    validate_quantity(args.quantity)
    Validate_side(args.side)
    Validate_symbol(args.symbol)
    Validate_type(args.type)

    service=OrderService()

    if args.type=="MARKET":
      response= service.market_order(symbol=args.symbol,side=args.side,quantity=args.quantity)
    elif args.type=="LIMIT":
      response=service.limit_order(symbol=args.symbol,side=args.side,quantity=args.quantity,price=args.price)
    
    print("\nOrder Placed Successfully")
    print("=" * 40)
    print(f"Symbol       : {response['symbol']}")
    print(f"Order ID     : {response['orderId']}")
    print(f"Side         : {response['side']}")
    print(f"Type         : {response['type']}")
    print(f"Status       : {response['status']}")
    print(f"Quantity     : {response['origQty']}")
    print(f"Executed Qty : {response['executedQty']}")
    print(f"Price        : {response['price']}")
    print("=" * 40)
   



try:
   main()
    


    
except ValidationError as e:
    print(f"Validation Error: {e}")
except BinanceAPIException as e:
    print(f"Binance Error: {e}")
except Exception as e:
    print(f"Unexpected Error: {e}")







 




