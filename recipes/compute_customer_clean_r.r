# -------------------------------------------------------------------------------- NOTEBOOK-CELL: CODE
library(dataiku)

# Recipe inputs
customer_data_clean <- dkuReadDataset("customer_data_clean", samplingMethod="head", nbRows=100000)

# Compute recipe outputs from inputs
# TODO: Replace this part by your actual code that computes the output, as a R dataframe or data table
customer_clean_r <- customer_data_clean # For this sample code, simply copy input to output


# Recipe outputs
dkuWriteDataset(customer_clean_r,"customer_clean_r")