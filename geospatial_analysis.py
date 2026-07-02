import pandas as pd
import matplotlib.pyplot as plt

print("Program Started")

df = pd.read_csv("sales_data.csv")

print("\nSALES DATA")
print(df.head())

print("\nMissing Values")
print(df.isnull().sum())

expansion = df[(df["Demand"] == "High") & (df["StorePresence"] == "No")]

print("\nBest Regions for Business Expansion")
print(expansion[["Region", "Sales"]])

print("\nAverage Sales:", df["Sales"].mean())

df.plot(x="Region", y="Sales", kind="bar")

plt.title("Geospatial Sales Analysis")
plt.xlabel("Regions")
plt.ylabel("Sales")
plt.show()

df.to_csv("geo_result.csv", index=False)

print("\nProject Completed Successfully")