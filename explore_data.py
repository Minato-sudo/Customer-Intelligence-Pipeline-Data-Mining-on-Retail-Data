"""
Fast data exploration using openpyxl read_only mode (avoids full Excel parsing overhead).
Reads sheet names, column headers, and a sample of rows without loading everything.
"""
import openpyxl
import sys

wb = openpyxl.load_workbook('/home/minato/Documents/Data_Mining_Assignment_2/online_retail_II.xlsx',
                             read_only=True, data_only=True)

print("Sheet names:", wb.sheetnames)

for shname in wb.sheetnames:
    ws = wb[shname]
    print(f"\n=== Sheet: {shname} ===")
    print(f"  Max rows: {ws.max_row}, Max cols: {ws.max_column}")

    rows_iter = ws.iter_rows(values_only=True)

    # Header
    header = next(rows_iter)
    print(f"  Columns: {list(header)}")

    # Sample first 15 rows
    print(f"  Sample rows:")
    for i, row in enumerate(rows_iter):
        if i >= 15:
            break
        print(f"    {row}")

wb.close()
print("\nDone exploring.")
