
This Python script generates a recurrence plot using daily streamflow data from a CAMELS catchment.

Before running the script:

1. Replace `*********.xlsx` in the code with the file path of your streamflow Excel file.
2. Replace `####### River` in the plot title with the corresponding river name.
3. Make sure the Excel file contains a column named `Discharge`.

The script removes missing discharge values, calculates the upper threshold for a target recurrence rate of 5%, and generates the recurrence plot.

Use the streamflow data provided in the `Streamflow_Data_Camels` folder to generate recurrence plots for the selected catchments.

