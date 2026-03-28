"""
Quick stats scan using openpyxl read_only mode.
Counts: rows, cancellations, nulls, UK rows, qty/price negatives, unique items.
"""
import openpyxl
from collections import Counter
import datetime

FILE = '/home/minato/Documents/Data_Mining_Assignment_2/online_retail_II.xlsx'

def scan_sheet(shname):
    wb = openpyxl.load_workbook(FILE, read_only=True, data_only=True)
    ws = wb[shname]
    rows_iter = ws.iter_rows(values_only=True)
    header = next(rows_iter)  # Invoice, StockCode, Description, Quantity, InvoiceDate, Price, Customer ID, Country
    idx = {c: i for i, c in enumerate(header)}

    total = 0
    cancelled = 0
    null_cust = 0
    null_desc = 0
    bad_qty = 0
    bad_price = 0
    uk_rows = 0
    non_uk = 0
    invoices = set()
    customers = set()
    stockcodes = set()
    desc_counter = Counter()
    min_date = None
    max_date = None

    for row in rows_iter:
        total += 1
        inv = str(row[idx['Invoice']]) if row[idx['Invoice']] is not None else ''
        qty = row[idx['Quantity']]
        price = row[idx['Price']]
        cust = row[idx['Customer ID']]
        country = row[idx['Country']]
        desc = row[idx['Description']]
        stock = row[idx['StockCode']]
        date = row[idx['InvoiceDate']]

        if inv.startswith('C'):
            cancelled += 1
        if cust is None:
            null_cust += 1
        if desc is None:
            null_desc += 1
        if qty is not None and qty <= 0:
            bad_qty += 1
        if price is not None and price <= 0:
            bad_price += 1
        if country == 'United Kingdom':
            uk_rows += 1
            # Only count UK data
            if desc:
                desc_counter[str(desc).strip().upper()] += 1
        else:
            non_uk += 1

        # Track dates
        if date and isinstance(date, datetime.datetime):
            if min_date is None or date < min_date:
                min_date = date
            if max_date is None or date > max_date:
                max_date = date

        invoices.add(inv)
        if cust:
            customers.add(cust)
        if stock:
            stockcodes.add(str(stock))

    wb.close()
    return {
        'total': total, 'cancelled': cancelled, 'null_cust': null_cust,
        'null_desc': null_desc, 'bad_qty': bad_qty, 'bad_price': bad_price,
        'uk_rows': uk_rows, 'non_uk': non_uk,
        'invoices': len(invoices), 'customers': len(customers), 'stockcodes': len(stockcodes),
        'min_date': min_date, 'max_date': max_date, 'top_descriptions': desc_counter.most_common(50)
    }

print("Scanning Sheet 1 (2009-2010)...")
s1 = scan_sheet('Year 2009-2010')
print(f"  Total rows: {s1['total']}")
print(f"  Cancelled: {s1['cancelled']}")
print(f"  Null Customer ID: {s1['null_cust']}")
print(f"  Null Description: {s1['null_desc']}")
print(f"  Bad Qty (<=0): {s1['bad_qty']}")
print(f"  Bad Price (<=0): {s1['bad_price']}")
print(f"  UK rows: {s1['uk_rows']}, Non-UK: {s1['non_uk']}")
print(f"  Unique invoices: {s1['invoices']}, customers: {s1['customers']}, stockcodes: {s1['stockcodes']}")
print(f"  Date range: {s1['min_date']} -> {s1['max_date']}")

print("\nScanning Sheet 2 (2010-2011)...")
s2 = scan_sheet('Year 2010-2011')
print(f"  Total rows: {s2['total']}")
print(f"  Cancelled: {s2['cancelled']}")
print(f"  Null Customer ID: {s2['null_cust']}")
print(f"  Null Description: {s2['null_desc']}")
print(f"  Bad Qty (<=0): {s2['bad_qty']}")
print(f"  Bad Price (<=0): {s2['bad_price']}")
print(f"  UK rows: {s2['uk_rows']}, Non-UK: {s2['non_uk']}")
print(f"  Unique invoices: {s2['invoices']}, customers: {s2['customers']}, stockcodes: {s2['stockcodes']}")
print(f"  Date range: {s2['min_date']} -> {s2['max_date']}")

print("\n=== Top 50 Descriptions (UK rows combined) ===")
# Merge counters
combined = Counter(dict(s1['top_descriptions'])) + Counter(dict(s2['top_descriptions']))
for d, c in combined.most_common(50):
    print(f"  {c:6d}  {d}")
