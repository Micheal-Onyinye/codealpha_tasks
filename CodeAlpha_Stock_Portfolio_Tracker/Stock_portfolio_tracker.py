
def stock_manager():

  stock_prices={"AAPL":120.23,"GOOGL":1346,"MSFT":210.34,"AMZN":1902.88,"TSLA":675.25}

  total_investment=0
  stock_portfolio=[]

  print("Welcome to stock portfolio manager \n")
  print("-"*50 + "\n")
  print("Available stocks:",stock_prices.keys())
  print("-"*50 + "\n")

  while True:
    stock_name=input("Enter stock symbol:").upper()
    print("-"*50 + "\n")
    
    if stock_name in stock_prices:
      while True:
        try:
          stock_quantity=int(input(f"Enter quantity for {stock_name} you want to buy:"))
          print("-"*50 + "\n")
          if stock_quantity > 0:
            break
          else:
            print("Please enter positive number for quantity\n")
            print("-"*50 + "\n")
        except ValueError:
            print("Invalid input. Please enter a valid number for quantity\n")
            print("-"*50 + "\n")
          
      stock_price=stock_prices[stock_name]
      stock_value=(stock_price*stock_quantity)
      total_investment+=stock_value
      stock_portfolio.append({"Name":stock_name, "Quantity":stock_quantity,"Price":stock_price, "Value":stock_value})
      print("Stock added to portfolio.\n")
      print("-"*50 + "\n")
      print(f"Current portfolio: {stock_portfolio}\n")
      print("-"*50 + "\n")
      print(f"Your Total investment is:{total_investment:.2f}\n")
      print("-"*50 + "\n")
    else:
      print(f"stock, {stock_name} not found. Please enter valid symbol.\n")
      print("-"*50 + "\n")

    add_another_stock=input("Do you want to add another stock? (yes/no):").lower()
    print("-"*50 + "\n")
    if add_another_stock != "yes":
      break


  
  save_as_file=input("Do you want to save stock portfolio as file (yes/no):").lower()
  print("-"*50 + "\n")
  if save_as_file == "yes":
        file_name="portfolio_summary.txt"

        with open(file_name,"w") as f:
          f.write("Your stock portfolio summary:\n")
          f.write("-"*50 + "\n")
          if not stock_portfolio:
            f.write("Portfolio is empty.\n")
          else:
            for stock in stock_portfolio:
              f.write("-"*50 + "\n")
              f.write(f"stock Name:{stock['Name']}, Quantity:{stock['Quantity']}, Price:{stock['Price']}, Value:{stock['Value']}\n")
              f.write("-"*50 + "\n")
            f.write(f"Total Investment: {total_investment}\n")
            print(f"Stock portfolio saved to {file_name}")

  print("Thank you for using stock portfolio manager.Goodbye!")

if __name__ == "__main__":
  stock_manager()


  