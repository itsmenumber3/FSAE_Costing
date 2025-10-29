# Costing Website

Welcome to the Costing Pages!

## Table of Contents
- [Introduction](#introduction)
- [Cleaning FSAE-A Spreadsheets](#cleaning-fsae-a-spreadsheets)
- [Features](#features)
- [Installation](#installation)
- [Usage](#usage)
- [Version History Parts](#version-history---parts)
- [Version History Assemblies](#version-history---assemblies)
- [CSV to LaTeX (PDF) Python Script Convertor](#csv-to-latex-pdf)
- [CSV to PDF (jsPDF) Web Convertor](#csv-to-pdf-jspdf)
- [Contributing](#contributing)

## Introduction
The costing website uses FSAE-A excel sheets of Materials, Processes, Process Multipliers, Fasteners and Tooling.

*No longer required with Script_2025 script provided there is still consiistency in provided document* Before creating each section there is some prefiltering of the spreadsheets to give consistency to all the data. 

For explicit cost rules details, visit the [FSAE-A Rules Addendum](https://www.saea.com.au/rules-documents-templates) - *Search cost and you'll eventually get there*.

For detailed instructions and guidelines for completing the cost report, vist the [SAE Cost Event Supplement](https://www.fsaeonline.com/cdsweb/gen/DownloadDocument.aspx?DocumentID=9536ac5d-9473-4788-a018-1198afa0c0f5) - *This should be V3.0*

## Features
- List the key features of the Costing Website. Highlight the functionalities that make it stand out and provide value to the users. 

## Installation
Download the html file to your computer then click on it to open it in a browser and start costing.

## Usage
- 

## Version History - Parts

### V2.02
- Corrected data in provided spreadsheet to have area and length for materials by dimensions and scripted and replaced
- Added a console logging of provided (word) and final (numerical) formulas in case of error checking

### V2.01
- Forgot to change drivetrain from DT to DR
- Also change selected materials to be sub total instead of line total for continuity
- Also add item order when selected item is added to selected tables

### V2.00
- New data tables from 2025 V1.0 cost event catalogue
- Size and unit 3 removed as only figuratively used for density so autofilled from data comments in scripting

### V1.09 - EOY 2024
- Adding a unit to material 867 


### V1.08
- Fixed container width to be 95% of window size instead of 1200px
- Allow processes with a multiplier comment to also allow none as selection for multiplier

### V1.07
- Tooling PVF value was being set to 120 for all composites however this isn't always the case so have fixed so that it now is an option of 3000 or 120 for the user to set.
- Fixing a float addition error that created .000001 values in section subtotals
- Flow on fix with floats and totals.

### V1.06
- Tooling cost to be divided by PVF value to improve accuracy

### V1.05
- 2dp sub totals were being set back to a string so weren't adding correctly
- Delete row in seleted tables now red
- drag and drop rearrange was only working in materials, now working in all 4 tables
- tooling - fracincl was set to placeholder instead of a value so broke the math, fixed

### V1.04
***Per Max's Request***
- Add drag and drop to re-arrange order of items in selected tables
- Include Fraction include as a setable value since it will be of use
- Add css styling because I definitely needed to focus on that...


### V1.03
- sub totals to 2 dp - fixed by ammending the output of process cost calculation


### V1.02
- Improved readability of details section and naming convention for export to csv

### V1.01
- Barebones system, collects all information from selected tables and puts into csv file for download.

## Version History - Assemblies

### V3.02
- Added a console logging of provided (word) and final (numerical) formulas in case of error checking

### V3.01
- Forgot to change drivetrain from DT to DR
- Also add item order when selected item is added to selected tables

### V3.00 - 2025
- Removed materials as that should only be use to make a part which is then added to an assembly
- New data tables from 2025 V1.0 cost event catalogue

### V2.01 - EOY 2024
- Forgot to shift the placement of part cost calculation when changing table structure
- Place a 0 for sub assembly cost when inserting parts

### V2.00
- Accepts subassemblies in addition to parts
- Fixed width of container to be 95% instead of 1200px (customer complaints)
- Add materials selection
- Match part fix with process multiplier selection

### V1.04
- Changing parts to have adjustable quantities with update buttons

### V1.03
- Updating to match tooling issue with composites PVF value being set wrong
- Fixing export totals to match fixes made in part system.

### V1.02
- Updating to match tooling issue with PVF

### V1.01
- Export to csv added
- Sortable selection tables

## CSV to LaTeX (PDF)
Uses LaTeX formatter to convert a csv and images to a PDF format after building the LaTeX

- Has issues regarding table dimensions
- Bage breaks need to be implemented manually
- Ortho view images need to be checked post building pdf

## CSV to PDF (jsPDF)
Alternative to LaTeX converter directly transforming to pdf without the need to build the LaTex file however further steps are required to stitch pdf's together after the fact as this is not possible within this web page

- Relatively untested so any problem could occur but appears more robust than the LaTeX version

## Contributing
Contact Jono for advice on updating anything