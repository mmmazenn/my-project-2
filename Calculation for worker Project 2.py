str_length = input("Please enter Lenghth: \n")
str_width = input("Please enter Width: \n")
str_price = input("How much for 1 Meter ? \n")
# Converting string inputs to float for calculation

Length = float(str_length)
Width = float(str_width)
Price_per_meter = float(str_price)  
# Calculating area
Area = Length * Width
# Calculating total cost
Total_Cost = Area*Price_per_meter
# coverting area and total cost to string for display
str_Area = str(Area)
str_Total_Cost = str(Total_Cost)
# Displaying the results
print("The total area is " + str_Area + " Meters. ")
print("The total cost is $" + str_Total_Cost + ".")







