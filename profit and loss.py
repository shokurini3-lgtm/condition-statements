actual_cost=float(input("please enter the actual cost amount"))
sale_amount=float(input("please enter the sale amount"))
if (sale_amount> actual_cost):
    profit= sale_amount-actual_cost
    print("total profit = ",profit)

else:
    loss=actual_cost-sale_amount
    print("total loss = ",loss)
