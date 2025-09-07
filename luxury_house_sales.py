import pandas as pd
import numpy as np

#Cleaning Steps:

# Load dataset
df = pd.read_csv("Luxury_Housing_Bangalore.csv")


# 1.Ticket_Price_Cr (currently object)

 # -Some rows look numeric but stored as strings.

  #-Convert to float (in crores).

df["Ticket_Price_Cr"] = (
    df["Ticket_Price_Cr"]
    .astype(str)                                # ensure all values are strings
    .str.replace(r"[^\d.]", "", regex=True)     # remove non-numeric chars
    .replace("", np.nan)                        # replace empty strings with NaN
    .astype(float)                              # convert to float
)


# 2. Handle Nulls

# Drop rows where BOTH Unit_Size_Sqft and Ticket_Price_Cr are null
df = df.dropna(subset=["Unit_Size_Sqft", "Ticket_Price_Cr"], how="all")

# Amenity_Score → fill with median
if "Amenity_Score" in df.columns:
    df["Amenity_Score"] = df["Amenity_Score"].fillna(df["Amenity_Score"].median())

# Buyer_Comments → fill with "No Comment"
if "Buyer_Comments" in df.columns:
    df["Buyer_Comments"] = df["Buyer_Comments"].fillna("No Comment")



# ===============================


# 3. Normalize Text Fields

text_cols = ["Configuration", "Micro_Market", "Developer_Name"]

for col in text_cols:
    if col in df.columns:
        df[col] = (
            df[col]
            .astype(str)            # ensure string
            .str.strip()            # remove leading/trailing spaces
            .str.upper()            # standardize to uppercase (e.g., 4bhk → 4BHK)
        )

# ===============================
# 4. Derive New Columns

# Price_per_Sqft = (Ticket_Price_Cr in Cr → INR) / Unit_Size_Sqft
if {"Ticket_Price_Cr", "Unit_Size_Sqft"}.issubset(df.columns):
    df["Price_per_Sqft"] = (
        (df["Ticket_Price_Cr"] * 1e7) / df["Unit_Size_Sqft"]
    )

# Quarter_Number from Purchase_Quarter (format YYYY-MM-DD → YYYY_Qn)
if "Purchase_Quarter" in df.columns:
    df["Purchase_Quarter"] = pd.to_datetime(df["Purchase_Quarter"], errors="coerce")
    df["Quarter_Number"] = (
        df["Purchase_Quarter"].dt.year.astype(str)
        + "_Q"
        + df["Purchase_Quarter"].dt.quarter.astype(str)
    )

# Booking_Flag: 1 if Booking_Status or Transaction_Type == 'Primary'

if "Booking_Status" in df.columns or "Transaction_Type" in df.columns:
    booking_status = (
        df["Booking_Status"].astype(str).str.upper()
        if "Booking_Status" in df.columns
        else pd.Series("", index=df.index)
    )
    transaction_type = (
        df["Transaction_Type"].astype(str).str.upper()
        if "Transaction_Type" in df.columns
        else pd.Series("", index=df.index)
    )

    df["Booking_Flag"] = np.where(
        (booking_status == "PRIMARY") | (transaction_type == "PRIMARY"),
        1,
        0
    )

#Unit_Size_Sqft,Ticket_Price_Cr &Price_per_Sqft→ fill with "forward types in rows"

cols = ["Unit_Size_Sqft", "Ticket_Price_Cr", "Price_per_Sqft"]

df[cols] = df[cols].fillna(df[cols].mean())

# Save Cleaned Data

df.to_csv("Luxury_Housing_Bangalore_Cleaned.csv", index=False)
print("✅ Cleaning & feature engineering completed. File saved as Luxury_Housing_Bangalore_Cleaned.csv")