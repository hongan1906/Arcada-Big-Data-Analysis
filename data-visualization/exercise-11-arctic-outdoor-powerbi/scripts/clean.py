import pandas as pd, json, re
from openpyxl import Workbook
from openpyxl.worksheet.table import Table, TableStyleInfo
from openpyxl.styles import Font

log = {}
raw = pd.read_excel('RAW.xlsx', header=3, dtype=object)
log['rows_after_header'] = len(raw)
df = raw.drop(columns=['Internal Code', 'Notes'])
total = df['Order ID'].astype(str).str.upper().eq('TOTAL')
log['total_row'] = int(total.sum()); df = df[~total]
empty = df.isna().all(axis=1)
log['empty_rows'] = int(empty.sum()); df = df[~empty].copy()

# leading/trailing spaces
txt = ['Order ID', 'Customer', 'Customer Type', 'City', 'Country', 'Sales Rep', 'Product', 'Category', 'Returned']
log['spaces'] = 0
for c in txt:
    s = df[c].astype(object)
    stripped = s.map(lambda v: v.strip() if isinstance(v, str) else v)
    log['spaces'] += int((s.notna() & (s != stripped)).sum()); df[c] = stripped

cmap = {'FIN': 'Finland', 'Suomi': 'Finland', 'SWE': 'Sweden', 'Sverige': 'Sweden', 'NOR': 'Norway', 'Norge': 'Norway',
        'EST': 'Estonia', 'LVA': 'Latvia', 'LTU': 'Lithuania'}
log['country'] = int(df['Country'].isin(cmap).sum()); df['Country'] = df['Country'].replace(cmap)
kmap = {'Clothes': 'Clothing', 'Ski': 'Skiing', 'Camp': 'Camping', 'Bikes': 'Cycling', 'Cyling': 'Cycling'}
log['category'] = int(df['Category'].isin(kmap).sum()); df['Category'] = df['Category'].replace(kmap)

d = df['Order Date']
log['text_dates'] = int(d.map(lambda v: isinstance(v, str)).sum())
df['Order Date'] = pd.to_datetime(d.map(lambda v: v if not isinstance(v, str) else pd.Timestamp(v)))
log['units_text'] = int(df['Units'].map(lambda v: isinstance(v, str)).sum())
df['Units'] = df['Units'].map(lambda v: int(re.sub(r'\D', '', v)) if isinstance(v, str) else int(v))
log['price_text'] = int(df['Unit Price (EUR)'].map(lambda v: isinstance(v, str)).sum())
df['Unit Price (EUR)'] = df['Unit Price (EUR)'].map(lambda v: float(re.sub(r'[^\d.]', '', v)) if isinstance(v, str) else float(v))
log['discount_blank'] = int(df['Discount %'].isna().sum())
df['Discount %'] = df['Discount %'].fillna(0).astype(float)
df['Unit Cost (EUR)'] = df['Unit Cost (EUR)'].astype(float)
log['returned_blank'] = int(df['Returned'].isna().sum())
log['returned_codes'] = int(df['Returned'].isin(['N', 'Y']).sum())
df['Returned'] = df['Returned'].fillna('No').replace({'N': 'No', 'Y': 'Yes'})

dup = df.duplicated()
log['duplicates'] = int(dup.sum()); df = df[~dup].reset_index(drop=True)
log['dup_ids_left'] = int(df['Order ID'].duplicated().sum())
log['final_rows'] = len(df)
assert sorted(df.Country.unique()) == sorted(['Finland', 'Sweden', 'Norway', 'Estonia', 'Latvia', 'Lithuania'])
assert sorted(df.Category.unique()) == sorted(['Skiing', 'Cycling', 'Hiking', 'Camping', 'Clothing'])
log['discount_range'] = [df['Discount %'].min(), df['Discount %'].max()]

# computed values (for checking and for answers)
df['Revenue (EUR)'] = df['Units'] * df['Unit Price (EUR)'] * (1 - df['Discount %'] / 100)
df['Cost (EUR)'] = df['Units'] * df['Unit Cost (EUR)']
df['Profit (EUR)'] = df['Revenue (EUR)'] - df['Cost (EUR)']
df.to_pickle('clean.pkl')

wb = Workbook(); ws = wb.active; ws.title = 'Sales'
cols = list(df.columns)
ws.append(cols)
n = len(df)
for i, r in enumerate(df.itertuples(index=False), start=2):
    row = list(r[:14])
    row[1] = row[1].to_pydatetime()
    row += [f'=J{i}*K{i}*(1-L{i}/100)', f'=J{i}*M{i}', f'=O{i}-P{i}']
    ws.append(row)
for i in range(2, n + 2):
    ws[f'B{i}'].number_format = 'dd.mm.yyyy'
    for c in 'KMOPQ':
        ws[f'{c}{i}'].number_format = '#,##0.00'
for row in ws.iter_rows():
    for c in row: c.font = Font(name='Arial', bold=c.row == 1)
widths = [13, 12, 20, 18, 12, 11, 16, 22, 11, 7, 15, 11, 15, 10, 14, 12, 13]
for i, w in enumerate(widths): ws.column_dimensions[chr(65 + i)].width = w
t = Table(displayName='Sales', ref=f'A1:Q{n + 1}')
t.tableStyleInfo = TableStyleInfo(name='TableStyleMedium2', showRowStripes=True)
ws.add_table(t); ws.freeze_panes = 'A2'
wb.save('ArcticOutdoor_Sales_CLEAN.xlsx')
json.dump(log, open('log.json', 'w'), indent=1, default=float)
print(json.dumps(log, indent=1, default=float))
print('Revenue sum', round(df['Revenue (EUR)'].sum(), 2))
