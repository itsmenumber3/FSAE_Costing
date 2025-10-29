import csv

with open("Scripts\tooling.html", "w") as file:
    # Write your HTML code here
    with open("FSAE_A_CSVs\Tooling.csv", "r") as csv_file:
        csv_reader = csv.reader(csv_file)
        headings = next(csv_reader)
        file.write("<table>\n")
        file.write("<colgroup>\n")
        file.write('<col span="4">\n')
        file.write('<col span="1" style="visibility: collapse"> <!-- Hide the C1 column -->\n')
        file.write('<col span="1">\n')
        file.write('<col span="1" style="visibility: collapse"> <!-- Hide the C2 column -->\n')
        file.write('<col span="1">\n')
        file.write('<col span="3" style="visibility: collapse"> <!-- Hide the cost and formula columns -->\n')
        file.write("</colgroup>\n")
        file.write("<thead>\n")
        file.write("<tr>\n")
        for heading in headings:
            file.write(f"\t<th>{heading}</th>\n")
        file.write("\t<th>Action</th>\n")
        file.write("</tr>\n")
        file.write("</thead>\n")
        file.write('<tbody id="toolingTable">\n')
        for row in csv_reader:
            file.write(f"<tr data-{headings[1].lower()}='{row[1]}' data-{headings[2].lower()}='{row[2]}' data-{headings[3].lower()}='{row[3]}' data-{headings[4].lower()}='{row[4]}' data-{headings[5].replace(" ","").lower()}='{row[5]}' data-{headings[6].lower()}='{row[6]}' data-{headings[7].replace(" ","").lower()}='{row[7]}' data-{headings[8].lower()}='{row[8]}' data-{headings[9].lower()}='{row[9]}' data-{headings[10].lower()}='{row[10]}'>\n")
            for i in range(len(row)):
                value = row[i]
                value = value.replace("<", "&lt;")
                value = value.replace(">", "&gt;")
                file.write(f"<td>{value}</td>\n")
            file.write('<td><button onclick="addToSelectedToolingTable(this)">Add to List</button></td>\n')
            file.write("</tr>\n")
        file.write("</tbody>\n")
        file.write("</table>\n")


print("done")