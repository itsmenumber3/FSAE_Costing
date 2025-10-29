import pandas as pd
import re

# Path to your Excel file
f_path = 'Script_2025/FSAEA25_Cost_Catalogues.xlsx'

# Load the Excel file
excel_f = pd.ExcelFile(f_path)

# Display sheet names
print("Sheets found:", excel_f.sheet_names)

# Display a brief outline of each sheet
# for sheet in excel_f.sheet_names:
#     print(f"\nSheet: {sheet}")
#     df = pd.read_excel(excel_f, sheet_name=sheet, nrows=5)  # Read first 5 rows
#     df = df.loc[:, ~df.columns.str.contains('^Unnamed')]  # Remove unnamed columns
#     print(df.columns.tolist())


# Convert the 'Materials' sheet to HTML and save to a file
materials_df = pd.read_excel(excel_f, sheet_name='Materials')
materials_df = materials_df.loc[:, ~materials_df.columns.str.contains('^Unnamed')]
print(materials_df.head())

materials_df.columns = materials_df.columns.str.replace(r'\[|\]', '', regex=True)
# Reorder columns so that 'Unit 1' follows 'Size 1' and 'Unit 2' follows 'Size 2'
cols = materials_df.columns.tolist()
if 'Size1' in cols and 'Unit 1' in cols:
    size1_idx = cols.index('Size1')
    unit1_idx = cols.index('Unit 1')
    if unit1_idx != size1_idx + 1:
        cols.insert(size1_idx, cols.pop(unit1_idx))
if 'Size2' in cols and 'Unit 2' in cols:
    size2_idx = cols.index('Size2')
    unit2_idx = cols.index('Unit 2')
    if unit2_idx != size2_idx + 1:
        cols.insert(size2_idx, cols.pop(unit2_idx))
materials_df = materials_df[cols]

def extract_first_number(comment):
    match = re.search(r'(\d+(\.\d+)?)', str(comment))
    return match.group(1) if match else None

if 'Formula' in materials_df.columns and 'Comments' in materials_df.columns:
    for idx, row in materials_df.iterrows():
        formula = str(row['Formula'])
        comment = row['Comments']
        if '[Density]' in formula:
            density_value = extract_first_number(comment)
            if density_value:
                materials_df.at[idx, 'Formula'] = formula.replace('[Density]', density_value)

materials_df = materials_df.fillna('')
materials_df['Formula'] = materials_df['Formula'].apply(lambda x: str(x).replace('=', ''))
materials_df['Formula'] = materials_df['Formula'].apply(lambda x: str(x).replace('^', '**'))
with open('Script_2025/materials.html', 'w', encoding='utf-8') as f:
    f.write("<table>\n")
    f.write("<colgroup>\n")
    f.write('<col span="8">\n')
    f.write('<col span="4" style="visibility: collapse"> <!-- Hide the cost and formula columns -->\n')
    f.write("</colgroup>\n")
    f.write("<thead>\n")
    f.write("<tr>\n")
    for heading in materials_df.columns.tolist():
        f.write(f"\t<th>{heading}</th>\n")
    f.write("\t<th>Action</th>\n")
    f.write("</tr>\n")
    f.write("</thead>\n")
    f.write('<tbody id="materialsTable">\n')
    for row in materials_df.itertuples(index=False):
        f.write("<tr")
        for i, col in enumerate(materials_df.columns):
            if col.lower() == 'comments':
                continue
            col_data = str(row[i]).replace("<", "&lt;").replace(">", "&gt;")
            f.write(f" data-{col.replace(' ','').lower()}='{col_data}'")
        f.write(">\n")
        for value in row:
            value = str(value).replace("<", "&lt;").replace(">", "&gt;")
            f.write(f"<td>{value}</td>\n")
        f.write('<td><button onclick="addToSelectedMaterialsTable(this)">Add to List</button></td>\n')
        f.write("</tr>\n")
    f.write("</tbody>\n")
    f.write("</table>\n")
print("\n'Materials' sheet has been converted to materials.html")
# Create a dropdown for suppliers
suppliers = materials_df['Supplier'].dropna().unique()
with open('Script_2025/material_suppliers.html', 'w', encoding='utf-8') as f:
    f.write('<option value="">Select supplier..</option>\n')
    for supplier in suppliers:
        f.write(f'<option value="{supplier}">{supplier}</option>\n')
print("\nMaterials suppliers list has been converted to materials_suppliers.html")

# Create a dropdown for categories
categories = materials_df['Category'].dropna().unique()
with open('Script_2025/material_categories.html', 'w', encoding='utf-8') as f:
    f.write('<option value="">Select category..</option>\n')
    for category in categories:
        f.write(f'<option value="{category}">{category}</option>\n')
print("\nMaterials categories list has been converted to materials_categories.html")


# Convert the 'Processes' sheet to HTML and save to a file
processes_df = pd.read_excel(excel_f, sheet_name='Processes')
processes_df = processes_df.loc[:, ~processes_df.columns.str.contains('^Unnamed')]
processes_df = processes_df.fillna('')
if 'Unit Cost' in processes_df.columns:
    processes_df['Unit Cost'] = pd.to_numeric(processes_df['Unit Cost'], errors='coerce').fillna(0.0)
print(processes_df.head())

with open('Script_2025/processes.html', 'w', encoding='utf-8') as f:
    f.write("<table>\n")
    f.write("<colgroup>\n")
    f.write(f'<col span="{len(processes_df.columns)}">\n')
    f.write("</colgroup>\n")
    f.write("<thead>\n")
    f.write("<tr>\n")
    for heading in processes_df.columns.tolist():
        f.write(f"\t<th>{heading}</th>\n")
    f.write("\t<th>Action</th>\n")
    f.write("</tr>\n")
    f.write("</thead>\n")
    f.write('<tbody id="processesTable">\n')
    for row in processes_df.itertuples(index=False):
        f.write("<tr")
        for i, col in enumerate(processes_df.columns):
            if col.lower() == 'comments':
                continue
            col_data = str(row[i]).replace("<", "&lt;").replace(">", "&gt;")
            f.write(f" data-{col.replace(' ','').lower()}='{col_data}'")
        f.write(">\n")
        for value in row:
            value = str(value).replace("<", "&lt;").replace(">", "&gt;")
            f.write(f"<td>{value}</td>\n")
        f.write('<td><button onclick="addToSelectedProcessesTable(this)">Add to List</button></td>\n')
        f.write("</tr>\n")
    f.write("</tbody>\n")
    f.write("</table>\n")
print("\n'Processes' sheet has been converted to processes.html")

# Create a dropdown for process categories
if 'Category' in processes_df.columns:
    process_categories = processes_df['Category'].dropna().unique()
    with open('Script_2025/process_categories.html', 'w', encoding='utf-8') as f:
        f.write('<option value="">Select category..</option>\n')
        for category in process_categories:
            f.write(f'<option value="{category}">{category}</option>\n')
    print("\nProcesses categories list has been converted to process_categories.html")

# Create a dropdown for process multipliers
multipliers_df = pd.read_excel(excel_f, sheet_name='Process Multipliers')
multipliers_df = multipliers_df.loc[:, ~multipliers_df.columns.str.contains('^Unnamed')]
multipliers_df = multipliers_df.fillna('')

with open('Script_2025/process_multipliers.html', 'w', encoding='utf-8') as f:
    for idx, row in multipliers_df.iterrows():
        value = str(row.get('Multiplier', 'None'))
        category = str(row.get('Category', 'General'))
        multiplier_value = str(row.get('Multiplier Value', '1'))
        if value == '':
            value = 'None'
        f.write(f'<option value="{value}" data-category="{category}" data-multipliervalue="{multiplier_value}">{value}</option>\n')
print("\nProcess multipliers list has been converted to process_multipliers.html")


# Convert the 'Fasteners' sheet to HTML and save to a file
fasteners_df = pd.read_excel(excel_f, sheet_name='Fasteners')
fasteners_df = fasteners_df.loc[:, ~fasteners_df.columns.str.contains('^Unnamed')]
fasteners_df = fasteners_df.fillna('')
fasteners_df = fasteners_df.rename(columns=lambda x: x.replace('Unit1', 'Unit 1').replace('Unit2', 'Unit 2'))
fasteners_df.columns = fasteners_df.columns.str.replace(r'\[|\]', '', regex=True)
# Reorder columns so that 'Unit 1' follows 'Size 1' and 'Unit 2' follows 'Size 2'
cols = fasteners_df.columns.tolist()
if 'Size1' in cols and 'Unit 1' in cols:
    size1_idx = cols.index('Size1')
    unit1_idx = cols.index('Unit 1')
    if unit1_idx != size1_idx + 1:
        cols.insert(size1_idx, cols.pop(unit1_idx))
if 'Size2' in cols and 'Unit 2' in cols:
    size2_idx = cols.index('Size2')
    unit2_idx = cols.index('Unit 2')
    if unit2_idx != size2_idx + 1:
        cols.insert(size2_idx, cols.pop(unit2_idx))
fasteners_df = fasteners_df[cols]
fasteners_df['Formula'] = fasteners_df['Formula'].astype(str)
fasteners_df['Formula'] = fasteners_df['Formula'].str.replace(r'SQRT\((.*?)\)', r'Math.sqrt(\1)', regex=True)
fasteners_df['Formula'] = fasteners_df['Formula'].str.replace(r'e\^(\(?[^\)]*\)?)', r'Math.exp(\1)', regex=True)
fasteners_df['Formula'] = fasteners_df['Formula'].apply(lambda x: str(x).replace('=', ''))
print(fasteners_df.head())
with open('Script_2025/fasteners.html', 'w', encoding='utf-8') as f:
    f.write("<table>\n")
    f.write("<colgroup>\n")
    f.write('<col span="2">\n')
    f.write('<col span="1" style="visibility: collapse"> <!-- Hide the cost and formula columns -->\n')
    f.write('<col span="5">\n')
    f.write('<col span="4" style="visibility: collapse"> <!-- Hide the cost and formula columns -->\n')
    f.write("</colgroup>\n")
    f.write("<thead>\n")
    f.write("<tr>\n")
    for heading in fasteners_df.columns.tolist():
        f.write(f"\t<th>{heading}</th>\n")
    f.write("\t<th>Action</th>\n")
    f.write("</tr>\n")
    f.write("</thead>\n")
    f.write('<tbody id="fastenersTable">\n')
    for row in fasteners_df.itertuples(index=False):
        f.write("<tr")
        for i, col in enumerate(fasteners_df.columns):
            if col.lower() == 'comments':
                continue
            col_data = str(row[i]).replace("<", "&lt;").replace(">", "&gt;")
            f.write(f" data-{col.replace(' ','').lower()}='{col_data}'")
        f.write(">\n")
        for value in row:
            value = str(value).replace("<", "&lt;").replace(">", "&gt;")
            f.write(f"<td>{value}</td>\n")
        f.write('<td><button onclick="addToSelectedFastenersTable(this)">Add to List</button></td>\n')
        f.write("</tr>\n")
    f.write("</tbody>\n")
    f.write("</table>\n")
print("\n'Fasteners' sheet has been converted to fasteners.html")

# Create a dropdown for fastener categories
if 'Category' in fasteners_df.columns:
    fastener_categories = fasteners_df['Category'].dropna().unique()
    with open('Script_2025/fastener_categories.html', 'w', encoding='utf-8') as f:
        f.write('<option value="">Select category..</option>\n')
        for category in fastener_categories:
            f.write(f'<option value="{category}">{category}</option>\n')
    print("\nFasteners categories list has been converted to fastener_categories.html")


# Convert the 'Tooling' sheet to HTML and save to a file
tooling_df = pd.read_excel(excel_f, sheet_name='Tooling')
tooling_df = tooling_df.fillna('')
tooling_df.columns = tooling_df.columns.str.replace(r'\[|\]', '', regex=True)
# Remove leading unnamed columns
tooling_df = tooling_df.loc[:, ~tooling_df.columns.str.contains('^Unnamed: 0$')]

# Rename the 11th column (index 10) to 'Formula' if it is unnamed
if tooling_df.columns[10].startswith('Unnamed'):
    tooling_df = tooling_df.rename(columns={tooling_df.columns[10]: 'Formula'})

tooling_df = tooling_df.rename(columns=lambda x: x.replace('Size1 Unit', 'Unit 1').replace('Size2 Unit', 'Unit 2'))

# Misc cleaning some of the data
for idx, row in tooling_df.iterrows():
    cost = str(row['Cost'])
    formula = str(row['Formula'])
    if '[Needs Calc]' in cost and 'm^2' in formula:
        tooling_df.at[idx, 'Formula'] = '[C1]*[Size1]'
    elif '[Needs Calc]' in cost and '=' not in formula:
        tooling_df.at[idx, 'Cost'] = tooling_df.at[idx, 'C1']
        tooling_df.at[idx, 'Units'] = formula
        tooling_df.at[idx, 'Formula'] = ''
        tooling_df.at[idx, 'C1'] = ''

tooling_df['Formula'] = tooling_df['Formula'].apply(lambda x: str(x).replace('=', ''))

print(tooling_df.head())
with open('Script_2025/tooling.html', 'w', encoding='utf-8') as f:
    f.write("<table>\n")
    f.write("<colgroup>\n")
    f.write(f'<col span="4">\n')
    f.write(f'<col span="3" style="visibility: collapse"> <!-- Hide the cost, unit and C1 columns -->\n')
    f.write(f'<col span="1">\n')
    f.write(f'<col span="1" style="visibility: collapse"> <!-- Hide the C2 column -->\n')
    f.write(f'<col span="1">\n')
    f.write(f'<col span="1" style="visibility: collapse"> <!-- Hide the formula column -->\n')
    f.write("</colgroup>\n")
    f.write("<thead>\n")
    f.write("<tr>\n")
    for heading in tooling_df.columns.tolist():
        f.write(f"\t<th>{heading}</th>\n")
    f.write("\t<th>Action</th>\n")
    f.write("</tr>\n")
    f.write("</thead>\n")
    f.write('<tbody id="toolingTable">\n')
    for row in tooling_df.itertuples(index=False):
        f.write("<tr")
        for i, col in enumerate(tooling_df.columns):
            if col.lower() == 'comments':
                continue
            col_data = str(row[i]).replace("<", "&lt;").replace(">", "&gt;")
            f.write(f" data-{col.replace(' ','').lower()}='{col_data}'")
        f.write(">\n")
        for value in row:
            value = str(value).replace("<", "&lt;").replace(">", "&gt;")
            f.write(f"<td>{value}</td>\n")
        f.write('<td><button onclick="addToSelectedToolingTable(this)">Add to List</button></td>\n')
        f.write("</tr>\n")
    f.write("</tbody>\n")
    f.write("</table>\n")
print("\n'Tooling' sheet has been converted to tooling.html")

# Create a dropdown for tooling categories
if 'Category' in tooling_df.columns:
    tooling_categories = tooling_df['Category'].dropna().unique()
    with open('Script_2025/tooling_categories.html', 'w', encoding='utf-8') as f:
        f.write('<option value="">Select category..</option>\n')
        for category in tooling_categories:
            f.write(f'<option value="{category}">{category}</option>\n')
    print("\nTooling categories list has been converted to tooling_categories.html")


