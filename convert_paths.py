import re

def convert_paths(input_str):
    # Split the input string into separate paths
    paths = input_str.strip().split("\n")
    
    # Initialize variables for images, csv, and pdf
    image_1 = None
    image_2 = None
    csv_file = None
    pdf_file = None
    
    # Define regular expressions for different file types
    image_pattern = re.compile(r'.*\.png$')
    csv_pattern = re.compile(r'.*\.csv$')
    pdf_pattern = re.compile(r'.*\.pdf$')

    # Iterate through paths and categorize them
    for path in paths:
        if image_pattern.match(path):
            if image_1 is None:
                image_1 = path.strip()
            else:
                image_2 = path.strip()
        elif csv_pattern.match(path):
            csv_file = path.strip()
        elif pdf_pattern.match(path):
            pdf_file = path.strip()
    
    # If all files are found, construct the output for csv_to_latex
    if csv_file and image_1 and pdf_file:
        # Create the output .tex path
        tex_file = "Data/" + csv_file.split("/")[-1].replace(".csv", ".tex")
        
        # Call the csv_to_latex function with the parsed paths
        output = f'csv_to_latex("{csv_file}", "{tex_file}", "{image_1}", "{image_2}", "{pdf_file}", "")'
        return output
    else:
        return "Error: Missing required files."

# Example usage
input_str = """7 SU Suspension System/SU_027000_A_image1.png 
7 SU Suspension System/SU_027000_A_image2.png 
Data/7 SU Suspension System/SU_027000_A.csv 
7 SU Suspension System/SU_027000_A.pdf"""

# Convert the paths and generate the csv_to_latex call
output = convert_paths(input_str)
print(output)