import pandas as pd  
import numpy as np 
data = {
    'CARS': ['BMW', 'FORD', 'TESLA', 'HONDA', 'TOYOTA'],
    'PRICE': [40000, np.nan, 60000, 22000, np.nan]
}

df = pd.DataFrame(data)   

df['PRICE'].fillna(df['PRICE'].mean(), inplace=True) 
print(df) 
print("Information about the DataFrame:", df.info()) 
car = input("Enter the car brand to check its price: ").upper() 
if car in df['CARS'].values:
    price = df.loc[df['CARS'] == car, 'PRICE'].values[0]
    print(f"The price of {car} is: ${price}") 
else: 
    print(f"{car} is not available in the dataset.") 
    print("If you would like to add it, please provide the price.") 
    choice = input("Do you want to add a new car? (yes/no): ").lower() 
    if choice == 'yes':
        new_price = float(input(f"Enter the price for {car}: "))
        new_entry = pd.DataFrame({'CARS': [car], 'PRICE': [new_price]})
        df = pd.concat([df, new_entry], ignore_index=True)
        print("Updated DataFrame:")
        print(df)
    else:
        print("No changes made to the dataset.")