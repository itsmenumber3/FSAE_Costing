import pandas as pd
import csv


def csv_to_latex(csv_file, output_file, image_1, image_2 = None, pdf = None, pdf2 = None):
    # Read CSV data and detect the maximum number of columns
    with open(csv_file, 'r') as f:
        reader = csv.reader(f)
        rows = list(reader)

    # Remove only trailing empty values (trailing commas)
    def remove_trailing_commas(row):
        while row and row[-1] == '':
            row.pop()  # Remove trailing empty values (from the right end)
        return row

    # Apply the trailing comma cleanup
    rows = [remove_trailing_commas(row) for row in rows]
    
    # Find the maximum number of columns in the file
    max_cols = max(len(row) for row in rows)
    for row in rows:
        for i in range(len(row)):
            if "^" in row[i]:
                row[i] = "$" + row[i] + "$"
            if "<=" in row[i]:
                row[i] = row[i].replace("<=", "$\leq$")
            elif "<" in row[i]:
                row[i] = row[i].replace("<", "$<$")
            if ">" in row[i]:
                row[i] = row[i].replace(">", "$>$")

    system = rows[2][1]
    print(system)
    match system:
        case "Brake System":
            colour = "blue!30"
            abbreviation = "BR"
        case "Drivetrain":
            colour = "green!30"
            abbreviation = "DT"
        case "Frame and Body":
            colour = "pink!30"
            abbreviation = "FR"
        case "Aerodynamic Devices":
            colour = "gray!30"
            abbreviation = "AD"
        case "Electrical":
            colour = "orange!60"
            abbreviation = "EL"
        case "Miscellaneous":
            colour = "purple!30"
            abbreviation = "MS"
            rows[2][1] = "Miscellaneous, Finish and Assembly"
        case "Steering System":
            colour = "brown!30"
            abbreviation = "ST"
        case "Suspension System":
            colour = "yellow!60"
            abbreviation = "SU"
        case "Wheels and Tires":
            colour = "gray!60"
            abbreviation = "WT"
    
    if rows[5][0] == "Part No.":
        rows[5][1] = f"E13-24-{abbreviation}-{rows[5][1]}-{rows[6][1]}"
    if rows[4][0] == "Assembly No.":
        rows[4][1] = f"E13-24-{abbreviation}-{rows[4][1]}-{rows[5][1]}"
    # Start the LaTeX document
    latex_template = r"""
\documentclass{article}
\usepackage[table,xcdraw]{xcolor}
\usepackage{booktabs}
\usepackage[showframe=false]{geometry}
\usepackage{graphicx}
\usepackage{geometry}
\geometry{a4paper, margin=1cm,landscape}


\newsavebox{\mybox}
\newenvironment{mytabularwrap}{\begin{lrbox}{\mybox}}
  {\end{lrbox}%
  \setbox0\hbox{\usebox\mybox}%
  \ifdim\wd0<\textwidth
      \usebox\mybox%
  \else
      \resizebox{\textwidth}{!}{\usebox\mybox}%
  \fi
  }

\begin{document}
\begin{figure}[ht]
\begin{minipage}[b]{.3\linewidth}

\begin{tabular}{| l | l |}
\hline
"""
    i=0
    # Add the title rows with color
    while len(rows[i]) > 0:
        if rows[i][0] == "":
            break
        latex_template += r"\cellcolor{"+ colour + r"} \textbf{" + rows[i][0]+ "} & "+f"{rows[i][1]}"+ r" \\" + "\n\hline\n"
        i+=1
        
    i+=1
    if image_2 is not None:
        latex_template += r"""
\end{tabular}
\end{minipage}\hfill
\begin{minipage}[b]{.3\linewidth}
    \centering"""
        latex_template += r"\includegraphics[width=0.4\linewidth]{"+ f"{image_1}" + r"}"
        latex_template += r"""
\end{minipage}
\begin{minipage}[b]{.3\linewidth}
    \centering"""
        latex_template += r"\includegraphics[width=0.4\linewidth]{"+ f"{image_2}" + r"}"
        latex_template += r"""
\end{minipage}
\\[10pt]
\begin{mytabularwrap}
\begin{tabular}{|l | l | l | l | l | l | l | l | l | l | l | l |}
"""
    else:
        latex_template += r"""
\end{tabular}
\end{minipage}\hfill
\begin{minipage}[b]{.3\linewidth}
    \centering"""
        latex_template += r"\includegraphics[width=0.4\linewidth]{"+ f"{image_1}" + r"}"
        latex_template += r"""
\end{minipage}
\\[10pt]
\begin{mytabularwrap}
\begin{tabular}{|l | l | l | l | l | l | l | l | l | l | l | l |}
"""

    while i < len(rows):
        if len(rows[i]) < 1:
            if i+1 == len(rows):
                break
            latex_template += r"""
\end{tabular}
\end{mytabularwrap}
\\[10pt]
\begin{mytabularwrap}"""
            latex_template += "\n"+  r"\begin{tabular}{" + "|l " * len(rows[i+1]) +"|}"
        elif rows[i][0] == "Item Order":
            latex_template += "\hline\n" + r"\rowcolor{"+ colour + r"} \textbf{" + rows[i][0]+ "} & "
            latex_template += " & ".join(rows[i][1:])+ r" \\" + "\n\hline\n"
            if rows[i+1][0] == "":
                padded_row = [''] * len(rows[i])
                latex_template += " & ".join(padded_row)+ r" \\" + "\n\hline\n"
        elif "Subtotal" in rows[i]:
            latex_template += "\multicolumn{1}{l}{} & ".join(rows[i][:-2])
            latex_template += " & \cellcolor{"+ colour + r"} \textbf{" + rows[i][-2] + "} & "+ rows[i][-1] + r" \\" + "\n"
            latex_template += "\cline{" + str(len(rows[i])-1) +"-"+ str(len(rows[i])) +"}"
        
        else:
            latex_template += " & ".join(rows[i])+ r" \\" + "\n\hline\n"
        i+=1

    
            
    
    # Add data rows, ensuring they have the same number of columns as the header
#     for row in rows[1:]:
#         padded_row = row + [''] * (max_cols - len(row))  # Pad with empty cells if the row has fewer columns
#         latex_template += " & ".join(padded_row[:max_cols]) + r" \\" + "\n\hline\n"
    
    # Close the LaTeX table
    latex_template += r"""
\end{tabular}
\end{mytabularwrap}
\end{figure}"""
    if pdf is not None:
        latex_template += r"""
\begin{figure}
\centering"""
        latex_template += r"\includegraphics[width=1\linewidth]{"+ f"{pdf}" + r"}"
        latex_template += r"""\end{figure}"""
    if pdf2 is not None:
        latex_template += r"""
\begin{figure}
\centering"""
        latex_template += r"\includegraphics[width=1\linewidth]{"+ f"{pdf2}" + r"}"
        latex_template += r"""\end{figure}"""
    latex_template += r"""
\end{document}
"""

    # Save to .tex file
    with open(output_file, 'w') as f:
        f.write(latex_template)
    
    print(f"LaTeX table saved to {output_file}")


# Usage example
# csv_file = "SU_020000_A.csv"
# output_file = "script_020000.tex"
# image = "SU_020014_A_image1.png"
# csv_to_latex(csv_file, output_file, image, image)

# Wheels and Tires
# csv_to_latex("Data/8 WT Wheels, Wheel Bearings & Tires/WT_190001_A.csv", "Data/WT_190001_A.tex", "8 WT Wheels, Wheel Bearings & Tires/WT_190001_A.png", None, "8 WT Wheels, Wheel Bearings & Tires/WT_190001_A.pdf", None)
# csv_to_latex("Data/8 WT Wheels, Wheel Bearings & Tires/WT_190000_A.csv", "Data/WT_190000_A.tex", "8 WT Wheels, Wheel Bearings & Tires/WT_190000_A.png", None, "8 WT Wheels, Wheel Bearings & Tires/WT_190000_A.pdf", None)


# Steering System
# csv_to_latex("Data/6 ST Steering System/ST_040000_A.csv", "Data/ST_040000_A.tex","6 ST Steering System/ST_040000 Steering Assem.png", "6 ST Steering System/ST_040000 Steering Assem B.png", "6 ST Steering System/ST_040000.pdf", None)
# csv_to_latex("Data/6 ST Steering System/ST_041000_E.csv", "Data/ST_041000_E.tex","6 ST Steering System/ST_041000 Steering Rack.png", "6 ST Steering System/ST_041000 Steering Rack B.png", "6 ST Steering System/ST_041000.pdf", "6 ST Steering System/ST_041000 BOM.pdf")
# csv_to_latex("Data/6 ST Steering System/ST_041001_E.csv", "Data/ST_041001_E.tex","6 ST Steering System/ST_041001 Housing.PNG", "6 ST Steering System/ST_041001 Housing B.PNG", "6 ST Steering System/ST_041001.pdf", None)
# csv_to_latex("Data/6 ST Steering System/ST_041002_E.csv", "Data/ST_041002_E.tex","6 ST Steering System/ST_041002 Rack End Cap.PNG", "6 ST Steering System/ST_041002 Rack End Cap B.PNG", "6 ST Steering System/ST_041002.pdf", None)
# csv_to_latex("Data/6 ST Steering System/ST_041003_E.csv", "Data/ST_041003_E.tex","6 ST Steering System/ST_041003 Rack Teeth.PNG", None, "6 ST Steering System/ST_041003.pdf", None)
# csv_to_latex("Data/6 ST Steering System/ST_041004_E.csv", "Data/ST_041004_E.tex","6 ST Steering System/ST_041004 Rack Casing.PNG", None, "6 ST Steering System/ST_041004.pdf", None)
# csv_to_latex("Data/6 ST Steering System/ST_041005_E.csv", "Data/ST_041005_E.tex","6 ST Steering System/ST_041005 Pinion Gear.PNG", "6 ST Steering System/ST_041005 Pinion Gear B.PNG", "6 ST Steering System/ST_041005.pdf", None)
# csv_to_latex("Data/6 ST Steering System/ST_041006_E.csv", "Data/ST_041006_E.tex","6 ST Steering System/ST_041006 Clevis.PNG", None, "6 ST Steering System/ST_041006.pdf", None)
# csv_to_latex("Data/6 ST Steering System/ST_041007_A.csv", "Data/ST_041007_A.tex","6 ST Steering System/ST_041007 Upper Bracket.jpg", None, "6 ST Steering System/ST_041007.pdf", None)
# csv_to_latex("Data/6 ST Steering System/ST_041008_A.csv", "Data/ST_041008_A.tex","6 ST Steering System/ST_041008 Lower Bracket.jpg", None, "6 ST Steering System/ST_041008.pdf", None)
# csv_to_latex("Data/6 ST Steering System/ST_041010_A.csv", "Data/ST_041010_A.tex","6 ST Steering System/ST_041010 Rack Spline Stub.PNG", "6 ST Steering System/ST_041010 Rack Spline Stub B.PNG", "6 ST Steering System/ST_041010.pdf", None)
# csv_to_latex("Data/6 ST Steering System/ST_041011_A.csv", "Data/ST_041011_A.tex","6 ST Steering System/ST_041011 Sensor Bracket.jpg", "6 ST Steering System/ST_041011 Sensor Bracket B .jpg", "6 ST Steering System/ST_041011.pdf", None)
# csv_to_latex("Data/6 ST Steering System/ST_041012_A.csv", "Data/ST_041012_A.tex","6 ST Steering System/ST_041012 Sensor Shaft Housing.jpg", None, "6 ST Steering System/ST_041012.pdf", None)
# csv_to_latex("Data/6 ST Steering System/ST_041013_A.csv", "Data/ST_041013_A.tex","6 ST Steering System/ST_041013 Cover.png", "6 ST Steering System/ST_041013 Cover B.png", "6 ST Steering System/ST_041013.pdf", None)
# csv_to_latex("Data/6 ST Steering System/ST_042000_A.csv", "Data/ST_042000_A.tex","6 ST Steering System/ST_042000 Column Assem.png", "6 ST Steering System/ST_042000 Column Assem B.png", "6 ST Steering System/ST_042000.pdf", None)
# csv_to_latex("Data/6 ST Steering System/ST_042001_A.csv", "Data/ST_042001_A.tex","6 ST Steering System/ST_042001 Column Tubing.jpeg", None, "6 ST Steering System/ST_042001.pdf", None)
# csv_to_latex("Data/6 ST Steering System/ST_042002_A.csv", "Data/ST_042002_A.tex","6 ST Steering System/ST_042002 Coupling.PNG", None, "6 ST Steering System/ST_042002.pdf", None)
# csv_to_latex("Data/6 ST Steering System/ST_042003_A.csv", "Data/ST_042003_A.tex","6 ST Steering System/ST_042003 Column Spline Stub.PNG", "6 ST Steering System/ST_042003 Column Spline Stub B.PNG", "6 ST Steering System/ST_042003.pdf", None)
# csv_to_latex("Data/6 ST Steering System/ST_043000_A.csv", "Data/ST_043000_A.tex","6 ST Steering System/ST_043000 Shaft Assem.png", "6 ST Steering System/ST_043000 Shaft Assem B.png", "6 ST Steering System/ST_043000.pdf", None)
# csv_to_latex("Data/6 ST Steering System/ST_043001_A.csv", "Data/ST_043001_A.tex","6 ST Steering System/ST_043001 Steering Shaft.PNG", "6 ST Steering System/ST_043001 Steering Shaft B.PNG", "6 ST Steering System/ST_043001.pdf", None)
# csv_to_latex("Data/6 ST Steering System/ST_043002_A.csv", "Data/ST_043002_A.tex","6 ST Steering System/ST_043002 Spline Stub.PNG", "6 ST Steering System/ST_043002 Spline Stub B.PNG", "6 ST Steering System/ST_043002.pdf", None)
# csv_to_latex("Data/6 ST Steering System/ST_043003_A.csv", "Data/ST_043003_A.tex","6 ST Steering System/ST_043003 Shaft Flange.jpg", None, "6 ST Steering System/ST_043003.pdf", None)
# csv_to_latex("Data/6 ST Steering System/ST_043004_A.csv", "Data/ST_043004_A.tex","6 ST Steering System/ST_043004 Dash Bracket.PNG", None, "6 ST Steering System/ST_043004.pdf", None)
# csv_to_latex("Data/6 ST Steering System/ST_043005_A.csv", "Data/ST_043005_A.tex","6 ST Steering System/ST_043005 Universal Joint.png", "6 ST Steering System/ST_043005 Universal Joint B.png", "6 ST Steering System/ST_043005.pdf", None)
# csv_to_latex("Data/6 ST Steering System/ST_043006_A.csv", "Data/ST_043006_A.tex","6 ST Steering System/ST_043006 Quick Release Female Side.PNG", "6 ST Steering System/ST_043006 Quick Release Female Side B.PNG", "6 ST Steering System/ST_043006.pdf", None)
# csv_to_latex("Data/6 ST Steering System/ST_043007_A.csv", "Data/ST_043007_A.tex","6 ST Steering System/ST_043007 Quick Release Male Side.PNG", "6 ST Steering System/ST_043007 Quick Release Male Side B.PNG", "6 ST Steering System/ST_043007.pdf", None)
# csv_to_latex("Data/6 ST Steering System/ST_043008_A.csv", "Data/ST_043008_A.tex", "6 ST Steering System/ST_043008_A B.png", None, "6 ST Steering System/ST_043008.pdf", None)


# Miscellaneous, Finish and Assembly

# csv_to_latex("Data/5 MS Miscellaneous, Finish & Assembly/MS_171000_A.csv", "Data/MS_171000_A.tex","5 MS Miscellaneous, Finish & Assembly/MS_171000_A.png", None, "5 MS Miscellaneous, Finish & Assembly/MS_171000_A.pdf", None)
# csv_to_latex("Data/5 MS Miscellaneous, Finish & Assembly/MS_171001_A.csv", "Data/MS_171001_A.tex","5 MS Miscellaneous, Finish & Assembly/MS_171001_A.png", None, "5 MS Miscellaneous, Finish & Assembly/MS_171001_A.pdf", None)
# csv_to_latex("Data/5 MS Miscellaneous, Finish & Assembly/MS_171002_A.csv", "Data/MS_171002_A.tex","5 MS Miscellaneous, Finish & Assembly/MS_171002_A.png", None, "5 MS Miscellaneous, Finish & Assembly/MS_171002_A.pdf", None)
# csv_to_latex("Data/5 MS Miscellaneous, Finish & Assembly/MS_172000_A.csv", "Data/MS_172000_A.tex","5 MS Miscellaneous, Finish & Assembly/MS_172000_A.png", None, "5 MS Miscellaneous, Finish & Assembly/MS_172000_A.pdf", None)
# csv_to_latex("Data/5 MS Miscellaneous, Finish & Assembly/MS_172001_A.csv", "Data/MS_172001_A.tex","5 MS Miscellaneous, Finish & Assembly/MS_172001_A.png", None, "5 MS Miscellaneous, Finish & Assembly/MS_172001_A.pdf", None)
# csv_to_latex("Data/5 MS Miscellaneous, Finish & Assembly/MS_172002_A.csv", "Data/MS_172002_A.tex","5 MS Miscellaneous, Finish & Assembly/MS_172002_A.png", None, "5 MS Miscellaneous, Finish & Assembly/MS_172002_A.pdf", None)
# csv_to_latex("Data/5 MS Miscellaneous, Finish & Assembly/MS_173000_A.csv", "Data/MS_173000_A.tex","5 MS Miscellaneous, Finish & Assembly/MS_173001_A.png", None, None, None)
# csv_to_latex("Data/5 MS Miscellaneous, Finish & Assembly/MS_173001_A.csv", "Data/MS_173001_A.tex","5 MS Miscellaneous, Finish & Assembly/MS_173001_A.png", None, None, None)


# Aerodynamic Devices
# csv_to_latex("Data/9 AD Aerodynamic Devices/Floor/AD_140000_A.csv","Data/AD_140000_A.tex","9 AD Aerodynamic Devices/Floor/AD_140000_A.png",None,"9 AD Aerodynamic Devices/Floor/AD_140000_A.pdf ",None)
# csv_to_latex("Data/9 AD Aerodynamic Devices/Floor/AD_140001-L_A.csv","Data/AD_140001-L_A.tex","9 AD Aerodynamic Devices/Floor/AD_140001_A.png",None,"9 AD Aerodynamic Devices/Floor/AD_140001-L_A.pdf",None)
# csv_to_latex("Data/9 AD Aerodynamic Devices/Floor/AD_140001-R_A.csv","Data/AD_140001-R_A.tex","9 AD Aerodynamic Devices/Floor/AD_140001_A.png",None,"9 AD Aerodynamic Devices/Floor/AD_140001-L_A.pdf",None)
# csv_to_latex("Data/9 AD Aerodynamic Devices/Floor/AD_140002-L_A.csv","Data/AD_140002-L_A.tex","9 AD Aerodynamic Devices/Floor/AD_140002_A.png",None,"9 AD Aerodynamic Devices/Floor/AD_140002-L_A.pdf",None)
# csv_to_latex("Data/9 AD Aerodynamic Devices/Floor/AD_140002-R_A.csv","Data/AD_140002-R_A.tex","9 AD Aerodynamic Devices/Floor/AD_140002_A.png",None,"9 AD Aerodynamic Devices/Floor/AD_140002-L_A.pdf",None)
# csv_to_latex("Data/9 AD Aerodynamic Devices/Floor/AD_140003-L_A.csv","Data/AD_140003-L_A.tex","9 AD Aerodynamic Devices/Floor/AD_140003_A.png",None,"9 AD Aerodynamic Devices/Floor/AD_140003-L_A.pdf",None)
# csv_to_latex("Data/9 AD Aerodynamic Devices/Floor/AD_140003-R_A.csv","Data/AD_140003-R_A.tex","9 AD Aerodynamic Devices/Floor/AD_140003_A.png",None,"9 AD Aerodynamic Devices/Floor/AD_140003-L_A.pdf",None)

# csv_to_latex("Data/9 AD Aerodynamic Devices/Front Wing/AD_110000_A.csv","Data/AD_110000_A.tex","9 AD Aerodynamic Devices/Front Wing/AD_110000_A.png",None,"9 AD Aerodynamic Devices/Front Wing/AD_110000_A.pdf",None)
# csv_to_latex("Data/9 AD Aerodynamic Devices/Front Wing/AD_110001-L_A.csv","Data/AD_110001-L_A.tex","9 AD Aerodynamic Devices/Front Wing/AD_110001-L_A.png",None,"9 AD Aerodynamic Devices/Front Wing/AD_110001-L_A.pdf",None)
# csv_to_latex("Data/9 AD Aerodynamic Devices/Front Wing/AD_110001-R_A.csv","Data/AD_110001-R_A.tex","9 AD Aerodynamic Devices/Front Wing/AD_110001-L_A.png",None,"9 AD Aerodynamic Devices/Front Wing/AD_110001-L_A.pdf",None)
# csv_to_latex("Data/9 AD Aerodynamic Devices/Front Wing/AD_110002-L_A.csv","Data/AD_110002-L_A.tex","9 AD Aerodynamic Devices/Front Wing/AD_110002-L_A.png",None,"9 AD Aerodynamic Devices/Front Wing/AD_110002-L_A.pdf",None)
# csv_to_latex("Data/9 AD Aerodynamic Devices/Front Wing/AD_110002-R_A.csv","Data/AD_110002-R_A.tex","9 AD Aerodynamic Devices/Front Wing/AD_110002-L_A.png",None,"9 AD Aerodynamic Devices/Front Wing/AD_110002-L_A.pdf",None)
# csv_to_latex("Data/9 AD Aerodynamic Devices/Front Wing/AD_110003-L_A.csv","Data/AD_110003-L_A.tex","9 AD Aerodynamic Devices/Front Wing/AD_110003-L_A.png",None,"9 AD Aerodynamic Devices/Front Wing/AD_110003-L_A.pdf",None)
# csv_to_latex("Data/9 AD Aerodynamic Devices/Front Wing/AD_110003-R_A.csv","Data/AD_110003-R_A.tex","9 AD Aerodynamic Devices/Front Wing/AD_110003-L_A.png",None,"9 AD Aerodynamic Devices/Front Wing/AD_110003-L_A.pdf",None)
# csv_to_latex("Data/9 AD Aerodynamic Devices/Front Wing/AD_110004_A.csv","Data/AD_110004_A.tex","9 AD Aerodynamic Devices/Front Wing/AD_110004_A.png",None,"9 AD Aerodynamic Devices/Front Wing/AD_110004_A.pdf",None)
# csv_to_latex("Data/9 AD Aerodynamic Devices/Front Wing/AD_110005-L_A.csv","Data/AD_110005-L_A.tex","9 AD Aerodynamic Devices/Front Wing/AD_110005-L_A.png",None,"9 AD Aerodynamic Devices/Front Wing/AD_110005-L_A.pdf",None)
# csv_to_latex("Data/9 AD Aerodynamic Devices/Front Wing/AD_110005-R_A.csv","Data/AD_110005-R_A.tex","9 AD Aerodynamic Devices/Front Wing/AD_110005-R_A.png",None,"9 AD Aerodynamic Devices/Front Wing/AD_110005-L_A.pdf",None)
# csv_to_latex("Data/9 AD Aerodynamic Devices/Front Wing/AD_110006-L_A.csv","Data/AD_110006-L_A.tex","9 AD Aerodynamic Devices/Front Wing/AD_110006-L_A.png",None,"9 AD Aerodynamic Devices/Front Wing/AD_110006-L_A.pdf",None)
# csv_to_latex("Data/9 AD Aerodynamic Devices/Front Wing/AD_110006-R_A.csv","Data/AD_110006-R_A.tex","9 AD Aerodynamic Devices/Front Wing/AD_110006-L_A.png",None,"9 AD Aerodynamic Devices/Front Wing/AD_110006-L_A.pdf",None)
# csv_to_latex("Data/9 AD Aerodynamic Devices/Front Wing/AD_110007-L_A.csv","Data/AD_110007-L_A.tex","9 AD Aerodynamic Devices/Front Wing/AD_110007-L_A.png",None,"9 AD Aerodynamic Devices/Front Wing/AD_110007-L_A.pdf",None)
# csv_to_latex("Data/9 AD Aerodynamic Devices/Front Wing/AD_110007-R_A.csv","Data/AD_110007-R_A.tex","9 AD Aerodynamic Devices/Front Wing/AD_110007-L_A.png",None,"9 AD Aerodynamic Devices/Front Wing/AD_110007-L_A.pdf",None)
# csv_to_latex("Data/9 AD Aerodynamic Devices/Front Wing/AD_110008-L_A.csv","Data/AD_110008-L_A.tex","9 AD Aerodynamic Devices/Front Wing/AD_110008-L_A.png",None,"9 AD Aerodynamic Devices/Front Wing/AD_110008-L_A.pdf",None)
# csv_to_latex("Data/9 AD Aerodynamic Devices/Front Wing/AD_110008-R_A.csv","Data/AD_110008-R_A.tex","9 AD Aerodynamic Devices/Front Wing/AD_110008-L_A.png",None,"9 AD Aerodynamic Devices/Front Wing/AD_110008-L_A.pdf",None)
# csv_to_latex("Data/9 AD Aerodynamic Devices/Front Wing/AD_110009_A.csv","Data/AD_110009_A.tex","9 AD Aerodynamic Devices/Front Wing/AD_110009_A.png",None,"9 AD Aerodynamic Devices/Front Wing/AD_110009_A.pdf",None)
# csv_to_latex("Data/9 AD Aerodynamic Devices/Front Wing/AD_110010-L_A.csv","Data/AD_110010-L_A.tex","9 AD Aerodynamic Devices/Front Wing/AD_110010-L_A.png",None,"9 AD Aerodynamic Devices/Front Wing/AD_110010-L_A.pdf",None)
# csv_to_latex("Data/9 AD Aerodynamic Devices/Front Wing/AD_110010-R_A.csv","Data/AD_110010-R_A.tex","9 AD Aerodynamic Devices/Front Wing/AD_110010-L_A.png",None,"9 AD Aerodynamic Devices/Front Wing/AD_110010-L_A.pdf",None)
# csv_to_latex("Data/9 AD Aerodynamic Devices/Front Wing/AD_110011-L_A.csv","Data/AD_110011-L_A.tex","9 AD Aerodynamic Devices/Front Wing/AD_110011-L_A.png",None,"9 AD Aerodynamic Devices/Front Wing/AD_110011-L_A.pdf",None)
# csv_to_latex("Data/9 AD Aerodynamic Devices/Front Wing/AD_110011-R_A.csv","Data/AD_110011-R_A.tex","9 AD Aerodynamic Devices/Front Wing/AD_110011-L_A.png",None,"9 AD Aerodynamic Devices/Front Wing/AD_110011-L_A.pdf",None)
# csv_to_latex("Data/9 AD Aerodynamic Devices/Front Wing/AD_110012_A.csv","Data/AD_110012_A.tex","9 AD Aerodynamic Devices/Front Wing/AD_110012_A.png",None,"9 AD Aerodynamic Devices/Front Wing/AD_110012_A.pdf",None)
# csv_to_latex("Data/9 AD Aerodynamic Devices/Front Wing/AD_110013_A.csv","Data/AD_110013_A.tex","9 AD Aerodynamic Devices/Front Wing/AD_110013_A.png",None,"9 AD Aerodynamic Devices/Front Wing/AD_110013_A.pdf",None)
# csv_to_latex("Data/9 AD Aerodynamic Devices/Front Wing/AD_110014_A.csv","Data/AD_110014_A.tex","9 AD Aerodynamic Devices/Front Wing/AD_110014_A.png",None,"9 AD Aerodynamic Devices/Front Wing/AD_110014_A.pdf",None)

# csv_to_latex("Data/9 AD Aerodynamic Devices/Rear Wing/AD_130000_A.csv","Data/AD_130000_A.tex","9 AD Aerodynamic Devices/Rear Wing/AD_130000_A.png",None,"9 AD Aerodynamic Devices/Rear Wing/AD_130000_A.pdf",None)
# csv_to_latex("Data/9 AD Aerodynamic Devices/Rear Wing/AD_130001_A.csv","Data/AD_130001_A.tex","9 AD Aerodynamic Devices/Rear Wing/AD_130001_A.png",None,"9 AD Aerodynamic Devices/Rear Wing/AD_130001_A.pdf",None)
# csv_to_latex("Data/9 AD Aerodynamic Devices/Rear Wing/AD_130002_A.csv","Data/AD_130002_A.tex","9 AD Aerodynamic Devices/Rear Wing/AD_130002_A.png",None,"9 AD Aerodynamic Devices/Rear Wing/AD_130002_A.pdf",None)
# csv_to_latex("Data/9 AD Aerodynamic Devices/Rear Wing/AD_130003_A.csv","Data/AD_130003_A.tex","9 AD Aerodynamic Devices/Rear Wing/AD_130003_A.png",None,"9 AD Aerodynamic Devices/Rear Wing/AD_130003_A.pdf",None)
# csv_to_latex("Data/9 AD Aerodynamic Devices/Rear Wing/AD_130004_A.csv","Data/AD_130004_A.tex","9 AD Aerodynamic Devices/Rear Wing/AD_130004_A.png",None,"9 AD Aerodynamic Devices/Rear Wing/AD_130004_A.pdf",None)
# csv_to_latex("Data/9 AD Aerodynamic Devices/Rear Wing/AD_130005_A.csv","Data/AD_130005_A.tex","9 AD Aerodynamic Devices/Rear Wing/AD_130005_A.png",None,"9 AD Aerodynamic Devices/Rear Wing/AD_130005_A.pdf",None)
# csv_to_latex("Data/9 AD Aerodynamic Devices/Rear Wing/AD_130006_A.csv","Data/AD_130006_A.tex","9 AD Aerodynamic Devices/Rear Wing/AD_130006_A.png",None,"9 AD Aerodynamic Devices/Rear Wing/AD_130006_A.pdf",None)
# csv_to_latex("Data/9 AD Aerodynamic Devices/Rear Wing/AD_130007_A.csv","Data/AD_130007_A.tex","9 AD Aerodynamic Devices/Rear Wing/AD_130007_A.png",None,"9 AD Aerodynamic Devices/Rear Wing/AD_130007_A.pdf",None)
# csv_to_latex("Data/9 AD Aerodynamic Devices/Rear Wing/AD_130008_A.csv","Data/AD_130008_A.tex","9 AD Aerodynamic Devices/Rear Wing/AD_130008_A.png",None,"9 AD Aerodynamic Devices/Rear Wing/AD_130008_A.pdf",None)
# csv_to_latex("Data/9 AD Aerodynamic Devices/Rear Wing/AD_130009_A.csv","Data/AD_130009_A.tex","9 AD Aerodynamic Devices/Rear Wing/AD_130009_A.png",None,"9 AD Aerodynamic Devices/Rear Wing/AD_130009_A.pdf",None)
# csv_to_latex("Data/9 AD Aerodynamic Devices/Rear Wing/AD_130010_A.csv","Data/AD_130010_A.tex","9 AD Aerodynamic Devices/Rear Wing/AD_130010_A.png",None,"9 AD Aerodynamic Devices/Rear Wing/AD_130010_A.pdf",None)
# csv_to_latex("Data/9 AD Aerodynamic Devices/Rear Wing/AD_130011_A.csv","Data/AD_130011_A.tex","9 AD Aerodynamic Devices/Rear Wing/AD_130011_A.png",None,"9 AD Aerodynamic Devices/Rear Wing/AD_130011_A.pdf",None)


# Suspension System
# csv_to_latex("Data/7 SU Suspension System/SU_020000_A.csv","Data/SU_020000_A.tex","7 SU Suspension System/SU_020000_A.png",None,"7 SU Suspension System/SU_020000_A.pdf",None)
# csv_to_latex("Data/7 SU Suspension System/SU_020001_A.csv","Data/SU_020001_A.tex","7 SU Suspension System/SU_020001_A_image1.png",None,"7 SU Suspension System/SU_020001_A.pdf",None)
# csv_to_latex("Data/7 SU Suspension System/SU_020002_A.csv","Data/SU_020002_A.tex","7 SU Suspension System/SU_020002_A_image1.png",None,"7 SU Suspension System/SU_020002_A.pdf",None)
# csv_to_latex("Data/7 SU Suspension System/SU_020003-L_A.csv","Data/SU_020003-L_A.tex","7 SU Suspension System/SU_020003_A_image1.png",None,"7 SU Suspension System/SU_020003_A.pdf",None)
# csv_to_latex("Data/7 SU Suspension System/SU_020003-R_A.csv","Data/SU_020003-R_A.tex","7 SU Suspension System/SU_020003_A_image1.png",None,"7 SU Suspension System/SU_020003_A.pdf",None)
# csv_to_latex("Data/7 SU Suspension System/SU_020004_A.csv","Data/SU_020004_A.tex","7 SU Suspension System/SU_020004_A_image1.png","7 SU Suspension System/SU_020004_A_image2.png","7 SU Suspension System/SU_020004_A.pdf",None)
# csv_to_latex("Data/7 SU Suspension System/SU_020005_A.csv", "Data/SU_020005_A.tex","7 SU Suspension System/SU_020005_A_image1.png","7 SU Suspension System/SU_020005_A_image2.png","7 SU Suspension System/SU_020005_A.pdf",None)
# csv_to_latex("Data/7 SU Suspension System/SU_020006-L_B.csv","Data/SU_020006-L_B.tex","7 SU Suspension System/SU_020006-L_B_image1.png","7 SU Suspension System/SU_020006-L_B_image2.png","7 SU Suspension System/SU_020006_A.pdf",None)
# csv_to_latex("Data/7 SU Suspension System/SU_020006-R_B.csv","Data/SU_020006-R_B.tex","7 SU Suspension System/SU_020006-R_B_image1.png","7 SU Suspension System/SU_020006-R_B_image2.png","7 SU Suspension System/SU_020006_A.pdf",None)
# csv_to_latex("Data/7 SU Suspension System/SU_020007_A.csv","Data/SU_020007_A.tex","7 SU Suspension System/SU_020007_A_image1.png","7 SU Suspension System/SU_020007_A_image2.png","7 SU Suspension System/SU_020007_A.pdf",None)
# csv_to_latex("Data/7 SU Suspension System/SU_020008-L_A.csv","Data/SU_020008-L_A.tex","7 SU Suspension System/SU_020008-L_A_image1.png","7 SU Suspension System/SU_020008-L_A_image2.png","7 SU Suspension System/SU_020006_A.pdf",None)
# csv_to_latex("Data/7 SU Suspension System/SU_020008-R_A.csv","Data/SU_020008-R_A.tex","7 SU Suspension System/SU_020008-R_A_image1.png","7 SU Suspension System/SU_020008-R_A_image2.png","7 SU Suspension System/SU_020006_A.pdf",None)
# csv_to_latex("Data/7 SU Suspension System/SU_020009_A.csv","Data/SU_020009_A.tex","7 SU Suspension System/SU_020009_A_image1.png","7 SU Suspension System/SU_020009_A_image2.png","7 SU Suspension System/SU_020009_A.pdf",None)
# csv_to_latex("Data/7 SU Suspension System/SU_020010_A.csv","Data/SU_020010_A.tex","7 SU Suspension System/SU_020010_A_image1.png",None,"7 SU Suspension System/SU_020010_A.pdf",None)
# csv_to_latex("Data/7 SU Suspension System/SU_020011_A.csv","Data/SU_020011_A.tex","7 SU Suspension System/SU_020011_A_image1.png",None,"7 SU Suspension System/SU_020011_A.pdf",None)
# csv_to_latex("Data/7 SU Suspension System/SU_020013-L_B.csv","Data/SU_020013-L_B.tex","7 SU Suspension System/SU_020013-L_B_image1.png","7 SU Suspension System/SU_020013-L_B_image2.png","7 SU Suspension System/SU_020013_B.pdf",None)
# csv_to_latex("Data/7 SU Suspension System/SU_020013-R_B.csv","Data/SU_020013-R_B.tex","7 SU Suspension System/SU_020013-R_B_image1.png","7 SU Suspension System/SU_020013-R_B_image2.png","7 SU Suspension System/SU_020013_B.pdf",None)
# csv_to_latex("Data/7 SU Suspension System/SU_020014_A.csv","Data/SU_020014_A.tex","7 SU Suspension System/SU_020014_A_image1.png",None,"7 SU Suspension System/SU_020014_A.pdf",None)
# csv_to_latex("Data/7 SU Suspension System/SU_020015-L_a.csv","Data/SU_020015-L_A.tex","7 SU Suspension System/SU_020015-L_A_image1.png","7 SU Suspension System/SU_020015-L_A_image2.png","7 SU Suspension System/SU_020015_A.pdf",None)
# csv_to_latex("Data/7 SU Suspension System/SU_020015-R_a.csv","Data/SU_020015-R_A.tex","7 SU Suspension System/SU_020015-R_A_image1.png","7 SU Suspension System/SU_020015-R_A_image2.png","7 SU Suspension System/SU_020015_A.pdf",None)
# csv_to_latex("Data/7 SU Suspension System/SU_020016_A.csv","Data/SU_020016_A.tex","7 SU Suspension System/SU_020016_A_image1.png",None,"7 SU Suspension System/SU_020016_A.pdf",None)

# csv_to_latex("Data/7 SU Suspension System/SU_021000_A.csv","Data/SU_021000_A.tex","7 SU Suspension System/SU_021000_A_image1.png","7 SU Suspension System/SU_021000_A_image2.png","7 SU Suspension System/SU_021000_A.pdf",None)
# csv_to_latex("Data/7 SU Suspension System/SU_021001_A.csv","Data/SU_021001_A.tex","7 SU Suspension System/SU_021001_A_image1.png",None,"7 SU Suspension System/SU_021001_A.pdf",None)
# csv_to_latex("Data/7 SU Suspension System/SU_021002_A.csv","Data/SU_021002_A.tex","7 SU Suspension System/SU_021002_A_image1.png",None,"7 SU Suspension System/SU_021002_A.pdf",None)
# csv_to_latex("Data/7 SU Suspension System/SU_021003_A.csv","Data/SU_021003_A.tex","7 SU Suspension System/SU_021003_A_image1.png",None,"7 SU Suspension System/SU_021003_A.pdf",None)

# csv_to_latex("Data/7 SU Suspension System/SU_022000-L_A.csv","Data/SU_022000-L_A.tex","7 SU Suspension System/SU_022000-L_A_image1.png","7 SU Suspension System/SU_022000-L_A_image2.png","7 SU Suspension System/SU_022000-L_A.pdf",None)
# csv_to_latex("Data/7 SU Suspension System/SU_022000-R_A.csv","Data/SU_022000-R_A.tex","7 SU Suspension System/SU_022000-R_A_image1.png","7 SU Suspension System/SU_022000-R_A_image2.png","7 SU Suspension System/SU_022000-R_A.pdf",None)
# csv_to_latex("Data/7 SU Suspension System/SU_022001_A.csv","Data/SU_022001_A.tex","7 SU Suspension System/SU_022001_A_image1.png",None,"7 SU Suspension System/SU_022001_A.pdf",None)
# csv_to_latex("Data/7 SU Suspension System/SU_022002_A.csv","Data/SU_022002_A.tex","7 SU Suspension System/SU_022002_A_image1.png",None,"7 SU Suspension System/SU_022002_A.pdf",None)
# csv_to_latex("Data/7 SU Suspension System/SU_022003_A.csv","Data/SU_022003_A.tex","7 SU Suspension System/SU_022003_A_image1.png",None,"7 SU Suspension System/SU_022003_A.pdf",None)
# csv_to_latex("Data/7 SU Suspension System/SU_022004_A.csv","Data/SU_022004_A.tex","7 SU Suspension System/SU_022004_A_image1.png",None,"7 SU Suspension System/SU_022004_A.pdf",None)

# csv_to_latex("Data/7 SU Suspension System/SU_023000_E.csv","Data/SU_023000_E.tex","7 SU Suspension System/SU_023000_E_image1.png","7 SU Suspension System/SU_023000_E_image2.png","7 SU Suspension System/SU_023000_E.pdf",None)
# csv_to_latex("Data/7 SU Suspension System/SU_023001_E.csv","Data/SU_023001_E.tex","7 SU Suspension System/SU_023001_E_image1.png",None,"7 SU Suspension System/SU_023001_E.pdf",None)
# csv_to_latex("Data/7 SU Suspension System/SU_023002_E.csv","Data/SU_023002_E.tex","7 SU Suspension System/SU_023002_E_image1.png",None,"7 SU Suspension System/SU_023002_E.pdf",None)
# csv_to_latex("Data/7 SU Suspension System/SU_023003_E.csv","Data/SU_023003_E.tex","7 SU Suspension System/SU_023003_E_image1.png",None,"7 SU Suspension System/SU_023003_E.pdf",None)
# csv_to_latex("Data/7 SU Suspension System/SU_023004_E.csv","Data/SU_023004_E.tex","7 SU Suspension System/SU_023004_E_image1.png",None,"7 SU Suspension System/SU_023004_E.pdf",None)
# csv_to_latex("Data/7 SU Suspension System/SU_023005_E.csv","Data/SU_023005_E.tex","7 SU Suspension System/SU_023005_E_image1.png",None,"7 SU Suspension System/SU_023005_E.pdf",None)

# csv_to_latex("Data/7 SU Suspension System/SU_024000_A.csv","Data/SU_024000_A.tex","7 SU Suspension System/SU_024000_A_image1.png","7 SU Suspension System/SU_024000_A_image2.png","7 SU Suspension System/SU_024000_A.pdf",None)
# csv_to_latex("Data/7 SU Suspension System/SU_024001_A.csv","Data/SU_024001_A.tex","7 SU Suspension System/SU_024001_A_image1.png",None,"7 SU Suspension System/SU_024001_A.pdf",None)
# csv_to_latex("Data/7 SU Suspension System/SU_024002_A.csv","Data/SU_024002_A.tex","7 SU Suspension System/SU_024002_A_image1.png",None,"7 SU Suspension System/SU_024002_A.pdf",None)
# csv_to_latex("Data/7 SU Suspension System/SU_024003_A.csv","Data/SU_024003_A.tex","7 SU Suspension System/SU_024003_A_image1.png",None,"7 SU Suspension System/SU_024003_A.pdf",None)

# csv_to_latex("Data/7 SU Suspension System/SU_025000_A.csv","Data/SU_025000_A.tex","7 SU Suspension System/SU_025000_A_image1.png",None,"7 SU Suspension System/SU_025000_A.pdf",None)
# csv_to_latex("Data/7 SU Suspension System/SU_025001_A.csv","Data/SU_025001_A.tex","7 SU Suspension System/SU_025001_A_image1.png",None,"7 SU Suspension System/SU_025001_A.pdf",None)

# csv_to_latex("Data/7 SU Suspension System/SU_026000_A.csv","Data/SU_026000_A.tex","7 SU Suspension System/SU_026000_A_image1.png","7 SU Suspension System/SU_026000_A_image2.png",None,"7 SU Suspension System/SU_026000_A.pdf")
# csv_to_latex("Data/7 SU Suspension System/SU_026001_A.csv","Data/SU_026001_A.tex","7 SU Suspension System/SU_026001_A_image1.png",None,"7 SU Suspension System/SU_026001_A.pdf",None)
# csv_to_latex("Data/7 SU Suspension System/SU_026002_A.csv","Data/SU_026002_A.tex","7 SU Suspension System/SU_026002_A_image1.png","7 SU Suspension System/SU_026002_A_image2.png","7 SU Suspension System/SU_026002_A.pdf",None)

# csv_to_latex("Data/7 SU Suspension System/SU_027000_A.csv","Data/SU_027000_A.tex","7 SU Suspension System/SU_027000_A_image1.png","7 SU Suspension System/SU_027000_A_image2.png","7 SU Suspension System/SU_027000_A.pdf",None)
# csv_to_latex("Data/7 SU Suspension System/SU_027001_A.csv","Data/SU_027001_A.tex","7 SU Suspension System/SU_027001_A_image1.png",None,"7 SU Suspension System/SU_027001_A.pdf",None)
# csv_to_latex("Data/7 SU Suspension System/SU_027002_A.csv","Data/SU_027002_A.tex","7 SU Suspension System/SU_027002_A_image1.png","7 SU Suspension System/SU_027002_A_image2.png","7 SU Suspension System/SU_027002_A.pdf",None)
# csv_to_latex("Data/7 SU Suspension System/SU_027003_A.csv","Data/SU_027003_A.tex","7 SU Suspension System/SU_027003_A_image1.png",None,"7 SU Suspension System/SU_027003_A.pdf",None)


# csv_to_latex("Data/7 SU Suspension System/SU_028000_A.csv","Data/SU_028000_A.tex","7 SU Suspension System/SU_028000_A_image1.png",None,"7 SU Suspension System/SU_028000_A.pdf",None)

# csv_to_latex("Data/7 SU Suspension System/SU_080000-L_A.csv","Data/SU_080000-L_A.tex","7 SU Suspension System/SU_080000_A.png",None,"7 SU Suspension System/SU_080000_A.pdf",None)
# csv_to_latex("Data/7 SU Suspension System/SU_080000-R_A.csv","Data/SU_080000-R_A.tex","7 SU Suspension System/SU_080000_A.png",None,"7 SU Suspension System/SU_080000_A.pdf",None)
# csv_to_latex("Data/7 SU Suspension System/SU_080001-L_A.csv","Data/SU_080001-L_A.tex","7 SU Suspension System/SU_080001-L_A.png",None,"7 SU Suspension System/SU_080001_A.pdf",None)
# csv_to_latex("Data/7 SU Suspension System/SU_080001-R_A.csv","Data/SU_080001-R_A.tex","7 SU Suspension System/SU_080001-R_A.png",None,"7 SU Suspension System/SU_080001_A.pdf",None)
# csv_to_latex("Data/7 SU Suspension System/SU_080002_A.csv","Data/SU_080002_A.tex","7 SU Suspension System/SU_080002_A.png",None,"7 SU Suspension System/SU_080002_A.pdf",None)
# csv_to_latex("Data/7 SU Suspension System/SU_080003_A.csv","Data/SU_080003_A.tex","7 SU Suspension System/SU_080003_A.png",None,"7 SU Suspension System/SU_080003_A.pdf",None)
# csv_to_latex("Data/7 SU Suspension System/SU_080004_A.csv","Data/SU_080004_A.tex","7 SU Suspension System/SU_080004_A.png",None,"7 SU Suspension System/SU_080004_A.pdf",None)
# csv_to_latex("Data/7 SU Suspension System/SU_080005-L_A.csv","Data/SU_080005-L_A.tex","7 SU Suspension System/SU_080005-L_A.png",None,"7 SU Suspension System/SU_080005_A.pdf",None)
# csv_to_latex("Data/7 SU Suspension System/SU_080005-R_A.csv","Data/SU_080005-R_A.tex","7 SU Suspension System/SU_080005-R_A.png",None,"7 SU Suspension System/SU_080005_A.pdf",None)
# csv_to_latex("Data/7 SU Suspension System/SU_PWB-4TG_A.csv","Data/SU_PWB-4TG_A.tex","7 SU Suspension System/SU_PWB-4TG_A_image1.png",None,"7 SU Suspension System/SU_PWB-4TG_A.pdf",None)
# csv_to_latex("Data/7 SU Suspension System/SU_PWB-5TG_A.csv","Data/SU_PWB-5TG_A.tex","7 SU Suspension System/SU_PWB-5TG_A_image1.png",None,"7 SU Suspension System/SU_PWB-5TG_A.pdf",None)
# csv_to_latex("Data/7 SU Suspension System/SU_RAB-4T_A.csv","Data/SU_RAB-4T_A.tex","7 SU Suspension System/SU_RAB-4T_A_image1.png",None,"7 SU Suspension System/SU_RAB-4T_A.pdf",None)
# csv_to_latex("Data/7 SU Suspension System/SU_RAM-4T_A.csv","Data/SU_RAM-4T_A.tex","7 SU Suspension System/SU_RAM-4T_A_image1.png",None,"7 SU Suspension System/SU_RAM-4T_A.pdf",None)


# Brake System

# csv_to_latex("Data/1 BR Brake System/BR_050000_A.csv","Data/BR_050000_A.tex","1 BR Brake System/BR_050000_A.png",None,"1 BR Brake System/BR_050000_A.pdf",None)
# csv_to_latex("Data/1 BR Brake System/BR_051000_A.csv","Data/BR_051000_A.tex","1 BR Brake System/BR_051000_A.png",None,"1 BR Brake System/BR_051000_A.pdf","1 BR Brake System/BR_051000-1_A.pdf")
# csv_to_latex("Data/1 BR Brake System/BR_051001_A.csv","Data/BR_051001_A.tex","1 BR Brake System/BR_051001_A.png",None,"1 BR Brake System/BR_051001_A.pdf",None)
# csv_to_latex("Data/1 BR Brake System/BR_051002_A.csv","Data/BR_051002_A.tex","1 BR Brake System/BR_051002_A.png",None,"1 BR Brake System/BR_051002_A.pdf",None)
# csv_to_latex("Data/1 BR Brake System/BR_051003_A.csv","Data/BR_051003_A.tex","1 BR Brake System/BR_051003_A.png",None,"1 BR Brake System/BR_051003_A.pdf",None)
# csv_to_latex("Data/1 BR Brake System/BR_051004_A.csv","Data/BR_051004_A.tex","1 BR Brake System/BR_051004_A.png",None,"1 BR Brake System/BR_051004_A.pdf",None)
# csv_to_latex("Data/1 BR Brake System/BR_051005_A.csv","Data/BR_051005_A.tex","1 BR Brake System/BR_051005_A.png",None,"1 BR Brake System/BR_051005_A.pdf",None)
# csv_to_latex("Data/1 BR Brake System/BR_051006_A.csv","Data/BR_051006_A.tex","1 BR Brake System/BR_051006_A.png",None,"1 BR Brake System/BR_051006_A.pdf",None)
# csv_to_latex("Data/1 BR Brake System/BR_051008_A.csv","Data/BR_051008_A.tex","1 BR Brake System/BR_051008_A.png",None,"1 BR Brake System/BR_051008_A.pdf",None)
# csv_to_latex("Data/1 BR Brake System/BR_051009_A.csv","Data/BR_051009_A.tex","1 BR Brake System/BR_051009_A.png",None,"1 BR Brake System/BR_051009_A.pdf",None)
# csv_to_latex("Data/1 BR Brake System/BR_051011_A.csv","Data/BR_051011_A.tex","1 BR Brake System/BR_051011_A.png",None,"1 BR Brake System/BR_051011_A.pdf",None)
# csv_to_latex("Data/1 BR Brake System/BR_052000_A.csv","Data/BR_052000_A.tex","1 BR Brake System/BR_052000_A.png",None,"1 BR Brake System/BR_052000_A.pdf",None)
# csv_to_latex("Data/1 BR Brake System/BR_052001_A.csv","Data/BR_052001_A.tex","1 BR Brake System/BR_052001_A.png",None,"1 BR Brake System/BR_052001_A.pdf",None)
# csv_to_latex("Data/1 BR Brake System/BR_052002_A.csv","Data/BR_052002_A.tex","1 BR Brake System/BR_052002_A.png",None,"1 BR Brake System/BR_052002_A.pdf",None)
# csv_to_latex("Data/1 BR Brake System/BR_052003_A.csv","Data/BR_052003_A.tex","1 BR Brake System/BR_052003_A.png",None,"1 BR Brake System/BR_052003_A.pdf",None)
# csv_to_latex("Data/1 BR Brake System/BR_052004_A.csv","Data/BR_052004_A.tex","1 BR Brake System/BR_052004_A.png",None,"1 BR Brake System/BR_052004_A.pdf",None)
# csv_to_latex("Data/1 BR Brake System/BR_052005_A.csv","Data/BR_052005_A.tex","1 BR Brake System/BR_052005_A.png",None,"1 BR Brake System/BR_052005_A.pdf",None)
# csv_to_latex("Data/1 BR Brake System/BR_052006_A.csv","Data/BR_052006_A.tex","1 BR Brake System/BR_052006_A.png",None,"1 BR Brake System/BR_052006_A.pdf",None)


#  Electrical System
# csv_to_latex("Data/4 EL Electrical/Dash/EL_090000_B.csv","Data/EL_090000_B.tex","4 EL Electrical/Dash/EL_090000_B.png",None,"4 EL Electrical/Dash/EL_090000_B.pdf",None)
# csv_to_latex("Data/4 EL Electrical/Dash/EL_090001_B.csv","Data/EL_090001_B.tex","4 EL Electrical/Dash/EL_090001_B.png",None,"4 EL Electrical/Dash/EL_090001_B.pdf",None)
# csv_to_latex("Data/4 EL Electrical/Dash/EL_090002_B.csv","Data/EL_090002_B.tex","4 EL Electrical/Dash/EL_090002_B.png",None,"4 EL Electrical/Dash/EL_090002_B.pdf",None)
# csv_to_latex("Data/4 EL Electrical/Dash/EL_090003_B.csv","Data/EL_090003_B.tex","4 EL Electrical/Dash/EL_090003_B.png",None,"4 EL Electrical/Dash/EL_090003_B.pdf",None)
# csv_to_latex("Data/4 EL Electrical/Dash/EL_090004_A.csv","Data/EL_090004_A.tex","4 EL Electrical/Dash/EL_090004_A.png",None,"4 EL Electrical/Dash/EL_090004_A.pdf",None)
# csv_to_latex("Data/4 EL Electrical/Dash/EL_090005_A.csv","Data/EL_090005_A.tex","4 EL Electrical/Dash/EL_090005_A.png",None,"4 EL Electrical/Dash/EL_090005_A.pdf",None)
# csv_to_latex("Data/4 EL Electrical/Dash/EL_090006_B.csv","Data/EL_090006_B.tex","4 EL Electrical/Dash/EL_090006_B.png",None,"4 EL Electrical/Dash/EL_090006_B.pdf",None)
# csv_to_latex("Data/4 EL Electrical/Dash/EL_090007_A.csv","Data/EL_090007_A.tex","4 EL Electrical/Dash/EL_090007_A.png",None,"4 EL Electrical/Dash/EL_090007_A.pdf",None)
# csv_to_latex("Data/4 EL Electrical/Dash/EL_090008_C.csv","Data/EL_090008_C.tex","4 EL Electrical/Dash/EL_090008_C_front.png","4 EL Electrical/Dash/EL_090008_C_rear.png","4 EL Electrical/Dash/EL_090008_C.pdf",None)



# csv_to_latex("Data/4 EL Electrical/Loom/EL_120000_A.csv","Data/EL_120000_A.tex","",None,"",None)
# csv_to_latex("Data/4 EL Electrical/Loom/EL_121000_A.csv","Data/EL_121000_A.tex","",None,"4 EL Electrical/Loom/EL_121000_A.pdf",None)
# csv_to_latex("Data/4 EL Electrical/Loom/EL_121001_A.csv","Data/EL_121001_A.tex","4 EL Electrical/Loom/EL_121001_A.png",None,"4 EL Electrical/Loom/EL_121001_A.pdf",None)
# csv_to_latex("Data/4 EL Electrical/Loom/EL_121002_A.csv","Data/EL_121002_A.tex","4 EL Electrical/Loom/EL_121002_A.png",None,"4 EL Electrical/Loom/EL_121002_A.pdf",None)
# csv_to_latex("Data/4 EL Electrical/Loom/EL_121003_A.csv","Data/EL_121003_A.tex","4 EL Electrical/Loom/EL_121003_A.png",None,"4 EL Electrical/Loom/EL_121003_A.pdf",None)
# csv_to_latex("Data/4 EL Electrical/Loom/EL_121004_A.csv","Data/EL_121004_A.tex","4 EL Electrical/Loom/EL_121004_A.png",None,"4 EL Electrical/Loom/EL_121004_A.pdf",None)

# csv_to_latex("Data/4 EL Electrical/Loom/EL_122000_A.csv","Data/EL_122000_A.tex","",None,"4 EL Electrical/Loom/EL_122000_A.pdf",None)
# csv_to_latex("Data/4 EL Electrical/Loom/EL_122001_A.csv","Data/EL_122001_A.tex","4 EL Electrical/Loom/EL_122001_A.png",None,"4 EL Electrical/Loom/EL_122001_A.pdf",None)
# csv_to_latex("Data/4 EL Electrical/Loom/EL_122002_A.csv","Data/EL_122002_A.tex","4 EL Electrical/Loom/EL_122002_A.png",None,"4 EL Electrical/Loom/EL_122002_A.pdf",None)

# csv_to_latex("Data/4 EL Electrical/Loom/EL_123000_A.csv","Data/EL_123000_A.tex","",None,"4 EL Electrical/Loom/EL_123000_A.pdf",None)


# csv_to_latex("Data/4 EL Electrical/Loom/EL_124000_A.csv","Data/EL_124000_A.tex","4 EL Electrical/Loom/EL_124000_A.png",None,"4 EL Electrical/Loom/EL_124000_A.pdf",None)
# csv_to_latex("Data/4 EL Electrical/Loom/EL_124001_A.csv","Data/EL_124001_A.tex","4 EL Electrical/Loom/EL_124001_A.png",None,"4 EL Electrical/Loom/EL_124001_A.pdf",None)
# csv_to_latex("Data/4 EL Electrical/Loom/EL_124002_A.csv","Data/EL_124002_A.tex","4 EL Electrical/Loom/EL_124002_A.png",None,"4 EL Electrical/Loom/EL_124002_A.pdf",None)
# csv_to_latex("Data/4 EL Electrical/Loom/EL_124003_A.csv","Data/EL_124003_A.tex","4 EL Electrical/Loom/EL_124003_A.png",None,"4 EL Electrical/Loom/EL_124003_A.pdf",None)

# Frame and Body
# csv_to_latex("Data/3 FR Frame & Body/FR_010000_A.csv","Data/FR_010000_A.tex","3 FR Frame & Body/FR_010000_A.PNG",None,"3 FR Frame & Body/FR_010000_A.pdf",None)
# csv_to_latex("Data/3 FR Frame & Body/FR_010001_A.csv","Data/FR_010001_A.tex","3 FR Frame & Body/FR_010001_A.PNG",None,"3 FR Frame & Body/FR_010001_A.pdf",None)
# csv_to_latex("Data/3 FR Frame & Body/FR_010002_A.csv","Data/FR_010002_A.tex","3 FR Frame & Body/FR_010002_A.PNG",None,"3 FR Frame & Body/FR_010002_A.pdf",None)
# csv_to_latex("Data/3 FR Frame & Body/FR_010003_A.csv","Data/FR_010003_A.tex","3 FR Frame & Body/FR_010003_A.PNG",None,"3 FR Frame & Body/FR_010003_A.pdf",None)
# csv_to_latex("Data/3 FR Frame & Body/FR_011000_A.csv","Data/FR_011000_A.tex","3 FR Frame & Body/FR_011000_A.PNG",None,"3 FR Frame & Body/FR_011000_A.pdf",None)
# csv_to_latex("Data/3 FR Frame & Body/FR_011001_A.csv","Data/FR_011001_A.tex","3 FR Frame & Body/FR_011001_A.PNG",None,"3 FR Frame & Body/FR_011001_A.pdf",None)
# csv_to_latex("Data/3 FR Frame & Body/FR_011002_B.csv","Data/FR_011002_B.tex","3 FR Frame & Body/FR_011002_B.PNG",None,"3 FR Frame & Body/FR_011002_B.pdf",None)
# csv_to_latex("Data/3 FR Frame & Body/FR_011003_A.csv","Data/FR_011003_A.tex","3 FR Frame & Body/FR_011003_A.PNG",None,"3 FR Frame & Body/FR_011003_A.pdf",None)
# csv_to_latex("Data/3 FR Frame & Body/FR_011004_A.csv","Data/FR_011004_A.tex","3 FR Frame & Body/FR_011004_A.PNG",None,"3 FR Frame & Body/FR_011004_A.pdf",None)
# csv_to_latex("Data/3 FR Frame & Body/FR_012000_A.csv","Data/FR_012000_A.tex","3 FR Frame & Body/FR_012000_A.PNG",None,"3 FR Frame & Body/FR_012000_A.pdf",None)
# csv_to_latex("Data/3 FR Frame & Body/FR_012001_A.csv","Data/FR_012001_A.tex","3 FR Frame & Body/FR_012001_A.PNG",None,"3 FR Frame & Body/FR_012001_A.pdf",None)
# csv_to_latex("Data/3 FR Frame & Body/FR_012002_A.csv","Data/FR_012002_A.tex","3 FR Frame & Body/FR_012002_A.PNG",None,"3 FR Frame & Body/FR_012002_A.pdf",None)
# csv_to_latex("Data/3 FR Frame & Body/FR_012003_A.csv","Data/FR_012003_A.tex","3 FR Frame & Body/FR_012003_A.PNG",None,"3 FR Frame & Body/FR_012003_A.pdf",None)
# csv_to_latex("Data/3 FR Frame & Body/FR_012004_A.csv","Data/FR_012004_A.tex","3 FR Frame & Body/FR_012004_A.PNG",None,"3 FR Frame & Body/FR_012004_A.pdf",None)
# csv_to_latex("Data/3 FR Frame & Body/FR_012005_A.csv","Data/FR_012005_A.tex","3 FR Frame & Body/FR_012005_A.PNG",None,"3 FR Frame & Body/FR_012005_A.pdf",None)
# csv_to_latex("Data/3 FR Frame & Body/FR_012006_A.csv","Data/FR_012006_A.tex","3 FR Frame & Body/FR_012006_A.PNG",None,"3 FR Frame & Body/FR_012006_A.pdf",None)
# csv_to_latex("Data/3 FR Frame & Body/FR_012007_A.csv","Data/FR_012007_A.tex","3 FR Frame & Body/FR_012007_A.PNG",None,"3 FR Frame & Body/FR_012007_A.pdf",None)
# csv_to_latex("Data/3 FR Frame & Body/FR_012008_A.csv","Data/FR_012008_A.tex","3 FR Frame & Body/FR_012008_A.PNG",None,"3 FR Frame & Body/FR_012008_A.pdf",None)
# csv_to_latex("Data/3 FR Frame & Body/FR_012009_A.csv","Data/FR_012009_A.tex","3 FR Frame & Body/FR_012009_A.PNG",None,"3 FR Frame & Body/FR_012009_A.pdf",None)
# csv_to_latex("Data/3 FR Frame & Body/FR_012010_A.csv","Data/FR_012010_A.tex","3 FR Frame & Body/FR_012010_A.PNG",None,"3 FR Frame & Body/FR_012010_A.pdf",None)
# csv_to_latex("Data/3 FR Frame & Body/FR_012011_A.csv","Data/FR_012011_A.tex","3 FR Frame & Body/FR_012011_A.PNG",None,"3 FR Frame & Body/FR_012011_A.pdf",None)
# csv_to_latex("Data/3 FR Frame & Body/FR_012012_A.csv","Data/FR_012012_A.tex","3 FR Frame & Body/FR_012012_A.PNG",None,"3 FR Frame & Body/FR_012012_A.pdf",None)
# csv_to_latex("Data/3 FR Frame & Body/FR_012013_A.csv","Data/FR_012013_A.tex","3 FR Frame & Body/FR_012013_A.PNG",None,"3 FR Frame & Body/FR_012013_A.pdf",None)
# csv_to_latex("Data/3 FR Frame & Body/FR_012014_A.csv","Data/FR_012014_A.tex","3 FR Frame & Body/FR_012014_A.PNG",None,"3 FR Frame & Body/FR_012014_A.pdf",None)
# csv_to_latex("Data/3 FR Frame & Body/FR_012015_A.csv","Data/FR_012015_A.tex","3 FR Frame & Body/FR_012015_A.PNG",None,"3 FR Frame & Body/FR_012015_A.pdf",None)
# csv_to_latex("Data/3 FR Frame & Body/FR_012016_A.csv","Data/FR_012016_A.tex","3 FR Frame & Body/FR_012016_A.PNG",None,"3 FR Frame & Body/FR_012016_A.pdf",None)
# csv_to_latex("Data/3 FR Frame & Body/FR_012017_A.csv","Data/FR_012017_A.tex","3 FR Frame & Body/FR_012017_A.PNG",None,"3 FR Frame & Body/FR_012017_A.pdf",None)
# csv_to_latex("Data/3 FR Frame & Body/FR_012018_A.csv","Data/FR_012018_A.tex","3 FR Frame & Body/FR_012018_A.PNG",None,"3 FR Frame & Body/FR_012018_A.pdf",None)
# csv_to_latex("Data/3 FR Frame & Body/FR_012019_A.csv","Data/FR_012019_A.tex","3 FR Frame & Body/FR_012019_A.PNG",None,"3 FR Frame & Body/FR_012019_A.pdf",None)
# csv_to_latex("Data/3 FR Frame & Body/FR_013000_A.csv","Data/FR_013000_A.tex","3 FR Frame & Body/FR_013000_A.PNG",None,"3 FR Frame & Body/FR_013000_A.pdf",None)
# csv_to_latex("Data/3 FR Frame & Body/FR_013001_A.csv","Data/FR_013001_A.tex","3 FR Frame & Body/FR_013001_A.PNG",None,"3 FR Frame & Body/FR_013001_A.pdf",None)
# csv_to_latex("Data/3 FR Frame & Body/FR_013002_A.csv","Data/FR_013002_A.tex","3 FR Frame & Body/FR_013002_A.PNG",None,"3 FR Frame & Body/FR_013002_A.pdf",None)
# csv_to_latex("Data/3 FR Frame & Body/FR_013003_A.csv","Data/FR_013003_A.tex","3 FR Frame & Body/FR_013003_A.PNG",None,"3 FR Frame & Body/FR_013003_A.pdf",None)
# csv_to_latex("Data/3 FR Frame & Body/FR_013004_A.csv","Data/FR_013004_A.tex","3 FR Frame & Body/FR_013004_A.PNG",None,"3 FR Frame & Body/FR_013004_A.pdf",None)
# csv_to_latex("Data/3 FR Frame & Body/FR_013005_A.csv","Data/FR_013005_A.tex","3 FR Frame & Body/FR_013005_A.PNG",None,"3 FR Frame & Body/FR_013005_A.pdf",None)
# csv_to_latex("Data/3 FR Frame & Body/FR_013006_A.csv","Data/FR_013006_A.tex","3 FR Frame & Body/FR_013006_A.PNG",None,"3 FR Frame & Body/FR_013006_A.pdf",None)
# csv_to_latex("Data/3 FR Frame & Body/FR_013007_A.csv","Data/FR_013007_A.tex","3 FR Frame & Body/FR_013007_A.PNG",None,"3 FR Frame & Body/FR_013007_A.pdf",None)
# csv_to_latex("Data/3 FR Frame & Body/FR_014001_A.csv","Data/FR_014001_A.tex","3 FR Frame & Body/FR_014001_A.PNG",None,"3 FR Frame & Body/FR_014001_A.pdf",None)
# csv_to_latex("Data/3 FR Frame & Body/FR_014002_A.csv","Data/FR_014002_A.tex","3 FR Frame & Body/FR_014002_A.PNG",None,"3 FR Frame & Body/FR_014002_A.pdf",None)
# csv_to_latex("Data/3 FR Frame & Body/FR_014003_A.csv","Data/FR_014003_A.tex","3 FR Frame & Body/FR_014003_A.PNG",None,"3 FR Frame & Body/FR_014003_A.pdf",None)
# csv_to_latex("Data/3 FR Frame & Body/FR_014004_A.csv","Data/FR_014004_A.tex","3 FR Frame & Body/FR_014004_A.PNG",None,"3 FR Frame & Body/FR_014004_A.pdf",None)
# csv_to_latex("Data/3 FR Frame & Body/FR_014005_A.csv","Data/FR_014005_A.tex","3 FR Frame & Body/FR_014005_A.PNG",None,"3 FR Frame & Body/FR_014005_A.pdf",None)


# csv_to_latex("Data/3 FR Frame & Body/Lift Bar/FR_220000_A.csv","Data/FR_220000_A.tex","3 FR Frame & Body/Lift Bar/FR_220000_A.PNG",None,"3 FR Frame & Body/Lift Bar/FR_220000_A.pdf",None)
# csv_to_latex("Data/3 FR Frame & Body/Lift Bar/FR_220001-L_A.csv","Data/FR_220001-L_A.tex","3 FR Frame & Body/Lift Bar/FR_220001-L_A.PNG",None,"3 FR Frame & Body/Lift Bar/FR_220001-L_A.pdf",None)
# csv_to_latex("Data/3 FR Frame & Body/Lift Bar/FR_220001-R_A.csv","Data/FR_220001-R_A.tex","3 FR Frame & Body/Lift Bar/FR_220001-R_A.PNG",None,"3 FR Frame & Body/Lift Bar/FR_220001-R_A.pdf",None)
# csv_to_latex("Data/3 FR Frame & Body/Lift Bar/FR_220002_A.csv","Data/FR_220002_A.tex","3 FR Frame & Body/Lift Bar/FR_220002_A.PNG",None,"3 FR Frame & Body/Lift Bar/FR_220002_A.pdf",None)


# csv_to_latex("Data/3 FR Frame & Body/Accelerator Pedal/FR_200000_A.csv","Data/FR_200000_A.tex","3 FR Frame & Body/Accelerator Pedal/FR_200000_A.PNG",None,"3 FR Frame & Body/Accelerator Pedal/FR_200000_A.pdf","3 FR Frame & Body/Accelerator Pedal/FR_200000-1_A.pdf")
# csv_to_latex("Data/3 FR Frame & Body/Accelerator Pedal/FR_200001_A.csv","Data/FR_200001_A.tex","3 FR Frame & Body/Accelerator Pedal/FR_200001_A.PNG",None,"3 FR Frame & Body/Accelerator Pedal/FR_200001_A.pdf",None)
# csv_to_latex("Data/3 FR Frame & Body/Accelerator Pedal/FR_200002_A.csv","Data/FR_200002_A.tex","3 FR Frame & Body/Accelerator Pedal/FR_200002_A.PNG",None,"3 FR Frame & Body/Accelerator Pedal/FR_200002_A.pdf",None)
# csv_to_latex("Data/3 FR Frame & Body/Accelerator Pedal/FR_200003_A.csv","Data/FR_200003_A.tex","3 FR Frame & Body/Accelerator Pedal/FR_200003_A.PNG",None,"3 FR Frame & Body/Accelerator Pedal/FR_200003_A.pdf",None)
# csv_to_latex("Data/3 FR Frame & Body/Accelerator Pedal/FR_200004_A.csv","Data/FR_200004_A.tex","3 FR Frame & Body/Accelerator Pedal/FR_200004_A.PNG",None,"3 FR Frame & Body/Accelerator Pedal/FR_200004_A.pdf",None)
# csv_to_latex("Data/3 FR Frame & Body/Accelerator Pedal/FR_200005_A.csv","Data/FR_200005_A.tex","3 FR Frame & Body/Accelerator Pedal/FR_200005_A.PNG",None,"3 FR Frame & Body/Accelerator Pedal/FR_200005_A.pdf",None)
# csv_to_latex("Data/3 FR Frame & Body/Accelerator Pedal/FR_200006_A.csv","Data/FR_200006_A.tex","3 FR Frame & Body/Accelerator Pedal/FR_200006_A.PNG",None,"3 FR Frame & Body/Accelerator Pedal/FR_200006_A.pdf",None)
# csv_to_latex("Data/3 FR Frame & Body/Accelerator Pedal/FR_200007_A.csv","Data/FR_200007_A.tex","3 FR Frame & Body/Accelerator Pedal/FR_200007_A.PNG",None,"3 FR Frame & Body/Accelerator Pedal/FR_200007_A.pdf",None)
# csv_to_latex("Data/3 FR Frame & Body/Accelerator Pedal/FR_200008_A.csv","Data/FR_200008_A.tex","3 FR Frame & Body/Accelerator Pedal/FR_200008_A.PNG",None,"3 FR Frame & Body/Accelerator Pedal/FR_200008_A.pdf",None)
# csv_to_latex("Data/3 FR Frame & Body/Accelerator Pedal/FR_210001_A.csv","Data/FR_210001_A.tex","3 FR Frame & Body/Accelerator Pedal/FR_210001_A.PNG",None,"3 FR Frame & Body/Accelerator Pedal/FR_210001_A.pdf",None)
# csv_to_latex("Data/3 FR Frame & Body/Accelerator Pedal/FR_210002_A.csv","Data/FR_210002_A.tex","3 FR Frame & Body/Accelerator Pedal/FR_210002_A.PNG",None,"3 FR Frame & Body/Accelerator Pedal/FR_210002_A.pdf",None)
# csv_to_latex("Data/3 FR Frame & Body/Accelerator Pedal/FR_210003_A.csv","Data/FR_210003_A.tex","3 FR Frame & Body/Accelerator Pedal/FR_210003_A.PNG",None,"3 FR Frame & Body/Accelerator Pedal/FR_210003_A.pdf",None)


# Drivetrain
# csv_to_latex("Data/2 DT Drivetrain/DT_060000_A.csv","Data/DT_060000_A.tex","2 DT Drivetrain/DT_060000_A.png",None,"2 DT Drivetrain/DT_060000_A.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/DT_060001_A.csv","Data/DT_060001_A.tex","2 DT Drivetrain/DT_060001_A.png",None,"2 DT Drivetrain/DT_060001_A.pdf",None)

# csv_to_latex("Data/2 DT Drivetrain/DT_061000_A.csv","Data/DT_061000_A.tex","2 DT Drivetrain/DT_061000_A.png",None,"2 DT Drivetrain/DT_061000_A.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/DT_061001_A.csv","Data/DT_061001_A.tex","2 DT Drivetrain/DT_061001_A.png",None,"2 DT Drivetrain/DT_061001_A.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/DT_061002_A.csv","Data/DT_061002_A.tex","2 DT Drivetrain/DT_061002_A.png",None,"2 DT Drivetrain/DT_061002_A.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/DT_061003_A.csv","Data/DT_061003_A.tex","2 DT Drivetrain/DT_061003_A.png",None,"2 DT Drivetrain/DT_061003_A.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/DT_061004_A.csv","Data/DT_061004_A.tex","2 DT Drivetrain/DT_061004_A.png",None,"2 DT Drivetrain/DT_061004_A.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/DT_061005_A.csv","Data/DT_061005_A.tex","2 DT Drivetrain/DT_061005_A.png",None,"2 DT Drivetrain/DT_061005_A.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/DT_061006_A.csv","Data/DT_061006_A.tex","2 DT Drivetrain/DT_061006_A.png",None,"2 DT Drivetrain/DT_061006_A.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/DT_061007_A.csv","Data/DT_061007_A.tex","2 DT Drivetrain/DT_061007_A.png",None,"2 DT Drivetrain/DT_061007_A.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/DT_061008_A.csv","Data/DT_061008_A.tex","2 DT Drivetrain/DT_061008_A.png",None,"2 DT Drivetrain/DT_061008_A.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/DT_061009_A.csv","Data/DT_061009_A.tex","2 DT Drivetrain/DT_061009_A.png",None,"2 DT Drivetrain/DT_061009_A.pdf",None)

# csv_to_latex("Data/2 DT Drivetrain/DT_062000_A.csv","Data/DT_062000_A.tex","2 DT Drivetrain/DT_062000_A.png",None,"2 DT Drivetrain/DT_062000_A.pdf","2 DT Drivetrain/DT_062000_A - Exploded.pdf")
# csv_to_latex("Data/2 DT Drivetrain/DT_062001_A.csv","Data/DT_062001_A.tex","2 DT Drivetrain/DT_062001_A.png",None,"2 DT Drivetrain/DT_062001_A.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/DT_062002_A.csv","Data/DT_062002_A.tex","2 DT Drivetrain/DT_062002_A.png",None,"2 DT Drivetrain/DT_062002_A.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/DT_062003_A.csv","Data/DT_062003_A.tex","2 DT Drivetrain/DT_062003_A.png",None,"2 DT Drivetrain/DT_062003_A.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/DT_062004_A.csv","Data/DT_062004_A.tex","2 DT Drivetrain/DT_062004_A.png",None,"2 DT Drivetrain/DT_062004_A.pdf", "2 DT Drivetrain/DT_062004_A Critical Features.pdf")
# csv_to_latex("Data/2 DT Drivetrain/DT_062005_A.csv","Data/DT_062005_A.tex","2 DT Drivetrain/DT_062005_A.png",None,"2 DT Drivetrain/DT_062005_A.pdf","2 DT Drivetrain/DT_062005_A Critical Features.pdf")
# csv_to_latex("Data/2 DT Drivetrain/DT_062006_A.csv","Data/DT_062006_A.tex","2 DT Drivetrain/DT_062006_A.png",None,"2 DT Drivetrain/DT_062006_A.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/DT_062007_A.csv","Data/DT_062007_A.tex","2 DT Drivetrain/DT_062007_A.png",None,"2 DT Drivetrain/DT_062007_A.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/DT_062008_A.csv","Data/DT_062008_A.tex","2 DT Drivetrain/DT_062008_A.png",None,"2 DT Drivetrain/DT_062008_A.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/DT_062009_A.csv","Data/DT_062009_A.tex","2 DT Drivetrain/DT_062009_A.png",None,"2 DT Drivetrain/DT_062009_A.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/DT_062010_A.csv","Data/DT_062010_A.tex","2 DT Drivetrain/DT_062010_A.png",None,"2 DT Drivetrain/DT_062010_A.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/DT_062011_A.csv","Data/DT_062011_A.tex","2 DT Drivetrain/DT_062011_A.png",None,"2 DT Drivetrain/DT_062011_A.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/DT_062012_A.csv","Data/DT_062012_A.tex","2 DT Drivetrain/DT_062012_A.png",None,"2 DT Drivetrain/DT_062012_A.pdf",None)

# csv_to_latex("Data/2 DT Drivetrain/DT_063000_A.csv","Data/DT_063000_A.tex","2 DT Drivetrain/DT_063000_A.png",None,"2 DT Drivetrain/DT_063000_A.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/DT_063001_A.csv","Data/DT_063001_A.tex","2 DT Drivetrain/DT_063001_A.png",None,"2 DT Drivetrain/DT_063001_A.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/DT_063002_A.csv","Data/DT_063002_A.tex","2 DT Drivetrain/DT_063002_A.png",None,"2 DT Drivetrain/DT_063002_A.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/DT_063003_A.csv","Data/DT_063003_A.tex","2 DT Drivetrain/DT_063003_A.png","2 DT Drivetrain/DT_063003_A (2).png","2 DT Drivetrain/DT_063003_A.pdf","2 DT Drivetrain/DT_063003_A Critical Features.pdf")
# csv_to_latex("Data/2 DT Drivetrain/DT_063004_A.csv","Data/DT_063004_A.tex","2 DT Drivetrain/DT_063004_A.png",None,"2 DT Drivetrain/DT_063004_A.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/DT_063005_A.csv","Data/DT_063005_A.tex","2 DT Drivetrain/DT_063005_A.png",None,"2 DT Drivetrain/DT_063005_A.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/DT_063006_A.csv","Data/DT_063006_A.tex","2 DT Drivetrain/DT_063006_A.png",None,"2 DT Drivetrain/DT_063006_A.pdf",None)

# csv_to_latex("Data/2 DT Drivetrain/DT_064000_A.csv","Data/DT_064000_A.tex","2 DT Drivetrain/DT_064000_A.png",None,"2 DT Drivetrain/DT_064000_A.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/DT_064002_A.csv","Data/DT_064002_A.tex","2 DT Drivetrain/DT_064002_A.png",None,"2 DT Drivetrain/DT_064002_A.pdf","2 DT Drivetrain/DT_064002_A  Critical Features.pdf")
# csv_to_latex("Data/2 DT Drivetrain/DT_064006_A.csv","Data/DT_064006_A.tex","2 DT Drivetrain/DT_064006_A.png",None,"2 DT Drivetrain/DT_064006_A.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/DT_064008_A.csv","Data/DT_064008_A.tex","2 DT Drivetrain/DT_064008_A.png",None,"2 DT Drivetrain/DT_064008_A.pdf","2 DT Drivetrain/DT_064008_A Critical Features.pdf")
# csv_to_latex("Data/2 DT Drivetrain/DT_064009_A.csv","Data/DT_064009_A.tex","2 DT Drivetrain/DT_064009_A.png",None,"2 DT Drivetrain/DT_064009_A.pdf","2 DT Drivetrain/DT_064009_A Critical Features.pdf")
# csv_to_latex("Data/2 DT Drivetrain/DT_064010_B.csv","Data/DT_064010_B.tex","2 DT Drivetrain/DT_064010_B.png",None,"2 DT Drivetrain/DT_064010_B.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/DT_064011_A.csv","Data/DT_064011_A.tex","2 DT Drivetrain/DT_064011_A.png",None,"2 DT Drivetrain/DT_064011_A.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/DT_064012_A.csv","Data/DT_064012_A.tex","2 DT Drivetrain/DT_064012.png",None,"2 DT Drivetrain/DT_064012_A.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/DT_064013_A.csv","Data/DT_064013_A.tex","2 DT Drivetrain/DT_064013_A.png",None,"2 DT Drivetrain/DT_064013_A.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/DT_064014_A.csv","Data/DT_064014_A.tex","2 DT Drivetrain/DT_064014_A.png",None,"2 DT Drivetrain/DT_064014_A.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/DT_064015_A.csv","Data/DT_064015_A.tex","2 DT Drivetrain/DT_064015_A.png",None,"2 DT Drivetrain/DT_064015_A.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/DT_064016_A.csv","Data/DT_064016_A.tex","2 DT Drivetrain/DT_064016_A.png",None,"2 DT Drivetrain/DT_064016_A.pdf",None)


# csv_to_latex("Data/2 DT Drivetrain/DT_150000_A.csv","Data/DT_150000_A.tex","2 DT Drivetrain/DT_150000.png",None,"2 DT Drivetrain/DT_150000.pdf","2 DT Drivetrain/DT_150000 - exploded.pdf")
# csv_to_latex("Data/2 DT Drivetrain/DT_150001_A.csv","Data/DT_150001_A.tex","2 DT Drivetrain/DT_150001.png",None,"2 DT Drivetrain/DT_150001.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/DT_150002_A.csv","Data/DT_150002_A.tex","2 DT Drivetrain/DT_150002_A.png",None,"2 DT Drivetrain/DT_150002.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/DT_150003_A.csv","Data/DT_150003_A.tex","2 DT Drivetrain/DT_150003_A.png",None,"2 DT Drivetrain/DT_150003_A.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/DT_150004_A.csv","Data/DT_150004_A.tex","2 DT Drivetrain/DT_150004.png",None,"2 DT Drivetrain/DT_150004.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/DT_150005_A.csv","Data/DT_150005_A.tex","2 DT Drivetrain/DT_150005.png",None,"2 DT Drivetrain/DT_150005.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/DT_150006_A.csv","Data/DT_150006_A.tex","2 DT Drivetrain/DT_150006.png",None,"2 DT Drivetrain/DT_150006.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/DT_150007_A.csv","Data/DT_150007_A.tex","2 DT Drivetrain/DT_150007.png",None,"2 DT Drivetrain/DT_150007.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/DT_150008_A.csv","Data/DT_150008_A.tex","2 DT Drivetrain/DT_150008.png",None,"2 DT Drivetrain/DT_150008.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/DT_150009_A.csv","Data/DT_150009_A.tex","2 DT Drivetrain/DT_150009.png",None,"2 DT Drivetrain/DT_150009.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/DT_150010_A.csv","Data/DT_150010_A.tex","2 DT Drivetrain/DT_150010.png",None,"2 DT Drivetrain/DT_150010.pdf",None)

# csv_to_latex("Data/2 DT Drivetrain/DT_160000_A.csv","Data/DT_160000_A.tex","2 DT Drivetrain/DT_160000.png",None,"2 DT Drivetrain/DT_160000.pdf","2 DT Drivetrain/DT_160000 - exploded.pdf")
# csv_to_latex("Data/2 DT Drivetrain/DT_160001_A.csv","Data/DT_160001_A.tex","2 DT Drivetrain/DT_160001.png",None,"2 DT Drivetrain/DT_160001.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/DT_161001_A.csv","Data/DT_161001_A.tex","2 DT Drivetrain/DT_161001.png",None,"2 DT Drivetrain/DT_161001.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/DT_161002_A.csv","Data/DT_161002_A.tex","2 DT Drivetrain/DT_161002.png",None,"2 DT Drivetrain/DT_161002.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/DT_161003_A.csv","Data/DT_161003_A.tex","2 DT Drivetrain/DT_161003.png",None,"2 DT Drivetrain/DT_161003.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/DT_162000_A.csv","Data/DT_162000_A.tex","2 DT Drivetrain/DT_162000.png",None,"2 DT Drivetrain/DT_162000.pdf","2 DT Drivetrain/DT_162000 - exploded.pdf")
# csv_to_latex("Data/2 DT Drivetrain/DT_162001_A.csv","Data/DT_162001_A.tex","",None,"",None)
# csv_to_latex("Data/2 DT Drivetrain/DT_162002_A.csv","Data/DT_162002_A.tex","2 DT Drivetrain/DT_162002.png",None,"",None)
# csv_to_latex("Data/2 DT Drivetrain/DT_162005_A.csv","Data/DT_162005_A.tex","2 DT Drivetrain/DT_162005.png",None,"2 DT Drivetrain/DT_162005.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/DT_162006_A.csv","Data/DT_162006_A.tex","2 DT Drivetrain/DT_162006.png",None,"2 DT Drivetrain/DT_162006.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/DT_162007_A.csv","Data/DT_162007_A.tex","2 DT Drivetrain/DT_162007.png",None,"2 DT Drivetrain/DT_162007.pdf",None)


# csv_to_latex("Data/2 DT Drivetrain/Motor cooling costing/DT_100000_A.csv","Data/DT_100000_A.tex","2 DT Drivetrain/Motor cooling costing/DT_100000_A.PNG",None,"2 DT Drivetrain/Motor cooling costing/DT_100000_A.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/Motor cooling costing/DT_100001_A.csv","Data/DT_100001_A.tex","2 DT Drivetrain/Motor cooling costing/DT_100001_A.PNG",None,"2 DT Drivetrain/Motor cooling costing/DT_100001_A.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/Motor cooling costing/DT_100002_A.csv","Data/DT_100002_A.tex","2 DT Drivetrain/Motor cooling costing/DT_100002_A.PNG",None,"2 DT Drivetrain/Motor cooling costing/DT_100002_A.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/Motor cooling costing/DT_100003-L_A.csv","Data/DT_100003-L_A.tex","2 DT Drivetrain/Motor cooling costing/DT_100003-L_A.PNG",None,"2 DT Drivetrain/Motor cooling costing/DT_100003-L_A.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/Motor cooling costing/DT_100003-R_A.csv","Data/DT_100003-R_A.tex","2 DT Drivetrain/Motor cooling costing/DT_100003-R_A.PNG",None,"2 DT Drivetrain/Motor cooling costing/DT_100003-R_A.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/Motor cooling costing/DT_101000_A.csv","Data/DT_101000_A.tex","2 DT Drivetrain/Motor cooling costing/DT_101000_A.PNG",None,"2 DT Drivetrain/Motor cooling costing/DT_101000_A.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/Motor cooling costing/DT_101001_A.csv","Data/DT_101001_A.tex","2 DT Drivetrain/Motor cooling costing/DT_101001_A.PNG",None,"2 DT Drivetrain/Motor cooling costing/DT_101001_A.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/Motor cooling costing/DT_101002_A.csv","Data/DT_101002_A.tex","2 DT Drivetrain/Motor cooling costing/DT_101002_A.PNG",None,"2 DT Drivetrain/Motor cooling costing/DT_101002_A.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/Motor cooling costing/DT_101003_A.csv","Data/DT_101003_A.tex","2 DT Drivetrain/Motor cooling costing/DT_101003_A.PNG",None,"2 DT Drivetrain/Motor cooling costing/DT_101003_A.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/Motor cooling costing/DT_101004_A.csv","Data/DT_101004_A.tex","2 DT Drivetrain/Motor cooling costing/DT_101004_A.PNG",None,"2 DT Drivetrain/Motor cooling costing/DT_101004_A.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/Motor cooling costing/DT_101005_A.csv","Data/DT_101005_A.tex","2 DT Drivetrain/Motor cooling costing/DT_101005_A.PNG",None,"2 DT Drivetrain/Motor cooling costing/DT_101005_A.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/Motor cooling costing/DT_101006_A.csv","Data/DT_101006_A.tex","2 DT Drivetrain/Motor cooling costing/DT_101006_A.PNG",None,"2 DT Drivetrain/Motor cooling costing/DT_101006_A.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/Motor cooling costing/DT_101007_A.csv","Data/DT_101007_A.tex","2 DT Drivetrain/Motor cooling costing/DT_101007_A.PNG",None,"2 DT Drivetrain/Motor cooling costing/DT_101007_A.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/Motor cooling costing/DT_101008_A.csv","Data/DT_101008_A.tex","2 DT Drivetrain/Motor cooling costing/DT_101008_A.PNG",None,"2 DT Drivetrain/Motor cooling costing/DT_101008_A.pdf",None)


# csv_to_latex("Data/2 DT Drivetrain/Gearbox costing/DT_030000_A.csv","Data/DT_030000_A.tex","2 DT Drivetrain/Gearbox costing/DT_030000_A.png",None,"2 DT Drivetrain/Gearbox costing/DT_030000_A.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/Gearbox costing/DT_030001_A.csv","Data/DT_030001_A.tex","2 DT Drivetrain/Gearbox costing/DT_030001_A.png",None,"2 DT Drivetrain/Gearbox costing/DT_030001_A.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/Gearbox costing/DT_030002_A.csv","Data/DT_030002_A.tex","2 DT Drivetrain/Gearbox costing/DT_030002_A.png",None,"2 DT Drivetrain/Gearbox costing/DT_030002_A.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/Gearbox costing/DT_030003_B.csv","Data/DT_030003_B.tex","2 DT Drivetrain/Gearbox costing/DT_030003_B.png",None,"2 DT Drivetrain/Gearbox costing/DT_030003_B.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/Gearbox costing/DT_030004_B.csv","Data/DT_030004_B.tex","2 DT Drivetrain/Gearbox costing/DT_030004_B.png",None,"2 DT Drivetrain/Gearbox costing/DT_030004_B.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/Gearbox costing/DT_030005_A.csv","Data/DT_030005_A.tex","2 DT Drivetrain/Gearbox costing/DT_030005_A.png",None,"2 DT Drivetrain/Gearbox costing/DT_030005_A.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/Gearbox costing/DT_030006_A.csv","Data/DT_030006_A.tex","2 DT Drivetrain/Gearbox costing/DT_030006_A.png",None,"2 DT Drivetrain/Gearbox costing/DT_030006_A.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/Gearbox costing/DT_030007_B.csv","Data/DT_030007_B.tex","2 DT Drivetrain/Gearbox costing/DT_030007_B.png",None,"2 DT Drivetrain/Gearbox costing/DT_030007_B.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/Gearbox costing/DT_030008_A.csv","Data/DT_030008_A.tex","2 DT Drivetrain/Gearbox costing/DT_030008_A.png",None,"2 DT Drivetrain/Gearbox costing/DT_030008_A.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/Gearbox costing/DT_030010_A.csv","Data/DT_030010_A.tex","2 DT Drivetrain/Gearbox costing/DT_030010_A.png",None,"2 DT Drivetrain/Gearbox costing/DT_030010_A.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/Gearbox costing/DT_030011_A.csv","Data/DT_030011_A.tex","2 DT Drivetrain/Gearbox costing/DT_030011_A.png",None,"2 DT Drivetrain/Gearbox costing/DT_030011_A.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/Gearbox costing/DT_030012_A.csv","Data/DT_030012_A.tex","2 DT Drivetrain/Gearbox costing/DT_030012_A.png",None,"2 DT Drivetrain/Gearbox costing/DT_030012_A.pdf",None)

# csv_to_latex("Data/2 DT Drivetrain/Gearbox costing/DT_031000_A.csv","Data/DT_031000_A.tex","2 DT Drivetrain/Gearbox costing/DT_031000_A.png",None,"2 DT Drivetrain/Gearbox costing/DT_031000_A.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/Gearbox costing/DT_031001_B.csv","Data/DT_031001_B.tex","2 DT Drivetrain/Gearbox costing/DT_031001_B.png",None,"2 DT Drivetrain/Gearbox costing/DT_031001_B.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/Gearbox costing/DT_031002_A.csv","Data/DT_031002_A.tex","2 DT Drivetrain/Gearbox costing/DT_031002_A.png",None,"2 DT Drivetrain/Gearbox costing/DT_031002_A.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/Gearbox costing/DT_031003_B.csv","Data/DT_031003_B.tex","2 DT Drivetrain/Gearbox costing/DT_031003_B.png",None,"2 DT Drivetrain/Gearbox costing/DT_031003_B.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/Gearbox costing/DT_031004_B.csv","Data/DT_031004_B.tex","2 DT Drivetrain/Gearbox costing/DT_031004_B.png",None,"2 DT Drivetrain/Gearbox costing/DT_031004_B.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/Gearbox costing/DT_031005_A.csv","Data/DT_031005_A.tex","2 DT Drivetrain/Gearbox costing/DT_031005_A.png",None,"2 DT Drivetrain/Gearbox costing/DT_031005_A.pdf",None)

# csv_to_latex("Data/2 DT Drivetrain/Gearbox costing/DT_032000_A.csv","Data/DT_032000_A.tex","2 DT Drivetrain/Gearbox costing/DT_032000_A.png",None,"2 DT Drivetrain/Gearbox costing/DT_032000_A.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/Gearbox costing/DT_032001_A.csv","Data/DT_032001_A.tex","2 DT Drivetrain/Gearbox costing/DT_032001_A.png",None,"2 DT Drivetrain/Gearbox costing/DT_032001_A.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/Gearbox costing/DT_032002_A.csv","Data/DT_032002_A.tex","2 DT Drivetrain/Gearbox costing/DT_032002_A.png",None,"2 DT Drivetrain/Gearbox costing/DT_032002_A.pdf",None)

# csv_to_latex("Data/2 DT Drivetrain/Accy cooling costing/DT_180000_A.csv","Data/DT_180000_A.tex","2 DT Drivetrain/Accy cooling costing/DT_180000_A.PNG",None,"2 DT Drivetrain/Accy cooling costing/DT_180000_A.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/Accy cooling costing/DT_180001-L_A.csv","Data/DT_180001-L_A.tex","2 DT Drivetrain/Accy cooling costing/DT_180001-L_A.PNG",None,"2 DT Drivetrain/Accy cooling costing/DT_180001-L_A.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/Accy cooling costing/DT_180001-R_A.csv","Data/DT_180001-R_A.tex","2 DT Drivetrain/Accy cooling costing/DT_180001-L_A.PNG",None,"2 DT Drivetrain/Accy cooling costing/DT_180001-L_A.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/Accy cooling costing/DT_180002-L_A.csv","Data/DT_180002-L_A.tex","2 DT Drivetrain/Accy cooling costing/DT_180002-L_A.PNG",None,"2 DT Drivetrain/Accy cooling costing/DT_180002-L_A.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/Accy cooling costing/DT_180002-R_A.csv","Data/DT_180002-R_A.tex","2 DT Drivetrain/Accy cooling costing/DT_180002-L_A.PNG",None,"2 DT Drivetrain/Accy cooling costing/DT_180002-L_A.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/Accy cooling costing/DT_180003_A.csv","Data/DT_180003_A.tex","2 DT Drivetrain/Accy cooling costing/DT_180003_A.PNG",None,"2 DT Drivetrain/Accy cooling costing/DT_180003_A.pdf",None)
# csv_to_latex("Data/2 DT Drivetrain/Accy cooling costing/DT_180004_A.csv","Data/DT_180004_A.tex","2 DT Drivetrain/Accy cooling costing/DT_180004_A.PNG",None,"2 DT Drivetrain/Accy cooling costing/DT_180004_A.pdf",None)


# Addendum

#csv_to_latex("Data/Addendum/BR_51008_A.csv","Data/Addendum/BR_51008_A.tex","1 BR Brake System/BR_051008_A.png",None,None,None)