import csv

with open("Scripts\processes_multipliers.html", "w") as file:
    # Write your HTML code here
    with open("FSAE_A_CSVs\Process_Multipliers.csv", "r") as csv_file:
        csv_reader = csv.reader(csv_file)
        headings = next(csv_reader)

        file.write('<select name="process_multipler" id="processesMultiplier">\n')
        for row in csv_reader:
            file.write(f'<option value="{row[1]}" data-{headings[2].lower()}="{row[2]}" data-{headings[3].replace(" ","").lower()}="{row[3]}">{row[1].replace(">", "&gt;")}</option>\n')
        file.write('</select>')
