
class ValidationError(Exception):
  pass


def Validate_symbol(symbol):
  if not symbol:
    raise ValidationError("symbol is required")

def Validate_side(side):
  side=side.upper()
  if side not in ("BUY","SELL"):
    raise ValidationError("side is required")
  return side

def Validate_type(order_type):
  order_type=order_type.upper()
  if order_type not in ("MARKET","LIMIT"):
    raise ValidationError("order_type is required")
  return order_type
  
def validate_quantity(order_quantity):
   if order_quantity<=0:
     raise ValidationError("quantity should not be zero")
   
def validate_price(order_type,price):

  if order_type=="LIMIT" and price is None:
    raise ValidationError("price is required for LIMIT orders")
  if price is not None and price<=0:
    raise ValidationError("price can not be zero")

