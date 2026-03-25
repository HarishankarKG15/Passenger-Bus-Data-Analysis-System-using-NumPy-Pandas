import pandas as pd
import numpy as np

data = {
    "Bus_No": [101, 102, 103, 104, 105],
    "Route": ["A-B", "B-C", "A-C", "C-D", "B-D"],
    "Passengers": [50, 40, 60, 30, 45],
    "Ticket_Price": [20, 25, 20, 30, 25],
    "Distance_km": [10, 15, 20, 25, 18]
}

df = pd.DataFrame(data)

print("---- Bus Data ----")
print(df)

df["Revenue"] = df["Passengers"] * df["Ticket_Price"]

total_passengers = np.sum(df["Passengers"])

avg_price = np.mean(df["Ticket_Price"])

max_passengers_bus = df.loc[df["Passengers"].idxmax()]

total_revenue = np.sum(df["Revenue"])

high_demand = df[df["Passengers"] > 40]

print("\n---- Analysis ----")
print("Total Passengers:", total_passengers)
print("Average Ticket Price:", avg_price)
print("Total Revenue:", total_revenue)

print("\nBus with Maximum Passengers:")
print(max_passengers_bus)

print("\nHigh Demand Buses (Passengers > 40):")
print(high_demand)