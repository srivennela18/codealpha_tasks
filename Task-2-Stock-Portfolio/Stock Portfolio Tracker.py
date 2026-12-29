stock_prices={"AAPL":180,"TSLA":250 ,"GOOGL" :200}
total_investment=0
portfolio=[]
choice="yes"
while choice=="yes":
    stock_name=input("enter the stock name :")
    quantity=int(input("enter the stock quantity :"))
    if stock_name in stock_prices:
        print("stock found")
        price = stock_prices[stock_name]
        investment = price * quantity
        total_investment += investment
        purchase = {"stock": stock_name,"quantity": quantity,"price": price,"investment": investment}
        portfolio.append(purchase)
        print("investment :",investment)
    else:
        print("stock not found")
    choice = input("Do you want to add another stock :")
print("\n----- Portfolio Summary -----")
for item in portfolio:
    print("Stock: ",item["stock"])
    print("Quantity :",item["quantity"])
    print("Price: ",item["price"])
    print("Investment: ",item["investment"])
print("total_investment is :",total_investment)