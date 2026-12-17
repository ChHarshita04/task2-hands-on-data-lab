
# =====================================================
# TASK 2: HANDS-ON DATA LAB IMPLEMENTATION
# Logistics Shipment Data Analysis
# =====================================================


# 1. IMPORTING LIBRARIES

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


# 2. CREATING THE DATASET

data = {
    'Shipment_ID': ['S001', 'S002', 'S003', 'S004', 'S005'],
    'Distance_km': [120, 250, 80, 300, 150],
    'Delivery_Time': [4.5, 7.2, 3.1, 8.5, 5.0],
    'Transportation_Cost': [500, 900, 350, 1100, 650],
    'Vehicle_Type': ['Truck', 'Van', 'Bike', 'Truck', 'Van']
}

df = pd.DataFrame(data)

print("\n--- ORIGINAL DATASET ---")
print(df)


# 3. DATA INSPECTION

print("\n--- FIRST FIVE RECORDS ---")
print(df.head())

print("\n--- DATASET SHAPE ---")
print(df.shape)

print("\n--- DATASET INFORMATION ---")
df.info()

print("\n--- STATISTICAL SUMMARY ---")
print(df.describe())

print("\n--- MISSING VALUES ---")
print(df.isnull().sum())


# 4. DATA CLEANING

# Creating a sample dataset with a missing value

sample = pd.DataFrame({
    'Shipment_ID': ['S001', 'S002', 'S003'],
    'Delivery_Time': [4.5, np.nan, 3.1]
})

print("\n--- DATA BEFORE CLEANING ---")
print(sample)

print("\n--- MISSING VALUE COUNT ---")
print(sample.isnull().sum())

# Filling missing values using the mean

sample['Delivery_Time'] = sample['Delivery_Time'].fillna(
    sample['Delivery_Time'].mean()
)

print("\n--- DATA AFTER CLEANING ---")
print(sample)


# 5. DATA MANIPULATION

# Selecting a single column
print("\n--- DISTANCE COLUMN ---")
print(df['Distance_km'])

# Selecting multiple columns
print("\n--- SELECTED COLUMNS ---")
print(df[['Shipment_ID', 'Distance_km']])

# Filtering shipments with distance greater than 150 km
print("\n--- SHIPMENTS ABOVE 150 KM ---")
print(df[df['Distance_km'] > 150])

# Sorting shipments by distance
print("\n--- SHIPMENTS SORTED BY DISTANCE ---")
print(df.sort_values(by='Distance_km'))


# 6. STATISTICAL ANALYSIS

print("\n--- AVERAGE DELIVERY TIME ---")
print(round(df['Delivery_Time'].mean(), 2))

print("\n--- MAXIMUM DELIVERY TIME ---")
print(df['Delivery_Time'].max())

print("\n--- MINIMUM DELIVERY TIME ---")
print(df['Delivery_Time'].min())

print("\n--- HIGHEST DISTANCE SHIPMENT ---")
print(
    df.loc[
        df['Distance_km'].idxmax(),
        ['Shipment_ID', 'Distance_km']
    ]
)


# 7. GROUPING AND AGGREGATION

print("\n--- AVERAGE DELIVERY TIME BY VEHICLE TYPE ---")

avg_delivery = df.groupby('Vehicle_Type')['Delivery_Time'].mean()

print(avg_delivery)

print("\n--- VEHICLE WITH HIGHEST AVERAGE DELIVERY TIME ---")
print(avg_delivery.idxmax())

print("\n--- HIGHEST AVERAGE DELIVERY TIME ---")
print(avg_delivery.max())


# 8. DATA VISUALIZATION

# Bar Chart: Delivery Time Comparison

plt.figure(figsize=(7, 5))

plt.bar(df['Shipment_ID'], df['Delivery_Time'])

plt.xlabel('Shipment ID')
plt.ylabel('Delivery Time (hours)')
plt.title('Shipment Delivery Time Comparison')

plt.tight_layout()
plt.show()


# Histogram: Distribution of Shipment Distances

plt.figure(figsize=(7, 5))

sns.histplot(
    data=df,
    x='Distance_km',
    bins=5,
    kde=True
)

plt.xlabel('Distance (km)')
plt.ylabel('Frequency')
plt.title('Distribution of Shipment Distances')

plt.tight_layout()
plt.show()


# Scatter Plot: Distance vs Delivery Time

plt.figure(figsize=(7, 5))

plt.scatter(df['Distance_km'], df['Delivery_Time'])

plt.xlabel('Distance (km)')
plt.ylabel('Delivery Time (hours)')
plt.title('Relationship Between Distance and Delivery Time')

plt.tight_layout()
plt.show()


# 9. FINAL INSIGHTS

print("\n--- FINAL INSIGHTS ---")

print("Shipment S004 has the highest delivery time of 8.5 hours.")

print("Shipment S003 has the lowest delivery time of 3.1 hours.")

print("Shipment S004 has the highest travel distance of 300 km.")

print("Shipment S003 has the lowest travel distance of 80 km.")

print("Truck has the highest average delivery time among the vehicle types.")

print("The sample data shows a positive relationship between distance and delivery time.")

print("\n--- ANALYSIS COMPLETED ---")
