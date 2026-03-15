import pandas as pd
from datetime import datetime
import os

# =========================
# FILE PATHS
# =========================
contracts_file = r"C:\Users\CFWP\Desktop\Attendance Test\UpdatedCodes\InputFiles\Feb\Contracts_232202694424.xlsx"
delivered_file  = r"C:\Users\CFWP\Desktop\Attendance Test\UpdatedCodes\InputFiles\Feb\Delivered.xlsx"
output_folder = r"C:\Users\CFWP\Desktop\Attendance Test\UpdatedCodes\OutputFiles"

# =========================
# SETTINGS
# =========================
start_date_limit = pd.to_datetime("2025-12-10")   

# =========================
# READ CONTRACTS FILE
# =========================
contracts_df = pd.read_excel(contracts_file)
contracts_df.columns = contracts_df.columns.str.strip()

contracts_df["Start Date"]  = pd.to_datetime(contracts_df["Start Date"], errors="coerce")
contracts_df["Expiry Date"] = pd.to_datetime(contracts_df["Expiry Date"], errors="coerce")

contracts_df["Contract No."] = contracts_df["Contract No."].astype(str)

# =========================
# REMOVE CANCELED
# =========================
contracts_df = contracts_df[
    contracts_df["Status"].astype(str).str.lower().str.strip() != "Canceled"
]

# =========================
# REMOVE BEFORE START DATE
# =========================
contracts_df = contracts_df[
    contracts_df["Start Date"] >= start_date_limit
]

# =========================
# REMOVE SAME START & EXPIRY
# =========================
contracts_df = contracts_df[
    contracts_df["Start Date"] != contracts_df["Expiry Date"]
]

# =========================
# READ DELIVERED FILE
# =========================
delivered_df = pd.read_excel(delivered_file)
delivered_df.columns = delivered_df.columns.str.strip()

delivered_df["Contract No."] = delivered_df["Contract No."].astype(str)

delivered_list = delivered_df["Contract No."].unique()


# =========================
# ADD YES / NO COLUMN
# =========================
contracts_df["Delivered_Flag"] = contracts_df["Contract No."].apply(
    lambda x: "YES" if x in delivered_list else "NO"
)

# =========================
# SAVE OUTPUT
# =========================
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

output_file = os.path.join(
    output_folder,
    f"Cleaned_Contracts_{timestamp}.xlsx"
)

contracts_df.to_excel(output_file, index=False)

print("File created successfully:")
print(output_file)
print("Total contracts:", len(contracts_df))
