import yfinance as yf

stock = input("Enter stock symbol: ").lower()
datatype = input("Head or Tail?: ").lower()
period = input("Period?: ").lower()
interval = input("Interval?: ").lower()

data = yf.download( (stock), period=period, interval=interval)
if datatype == "head":
    print(data.head())
if datatype == "tail":
    print(data.tail())

input("Press Enter to exit...")