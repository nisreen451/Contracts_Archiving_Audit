# Contracts_Archiving_Audit
This Python script processes a list of contracts, filters out unwanted records, checks which contracts have been delivered, and exports a cleaned and annotated Excel file for archiving or audit purposes.
Functionality Overview

Read input files

Contracts_232202694424.xlsx → main contracts data

Delivered.xlsx → list of contracts that have been delivered

Preprocess contracts data

Strip extra spaces from column headers.

Convert Start Date and Expiry Date to datetime format.

Ensure Contract No. is a string for consistent matching.

Filter contracts

Remove contracts with Status = "Canceled".

Keep only contracts that start on or after 2025-12-10.

Remove contracts where Start Date = Expiry Date (invalid contracts).

Flag delivered contracts

Compare each contract against the Delivered.xlsx list.

Add a new column Delivered_Flag with YES if the contract is delivered, otherwise NO.

Save output

Exports a cleaned Excel file to the specified OutputFiles folder.

Filename includes a timestamp for versioning, e.g., Cleaned_Contracts_20260315_120501.xlsx.

Summary Output

Prints the path of the saved file.

Prints total number of contracts after filtering.
