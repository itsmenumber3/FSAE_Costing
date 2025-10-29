#include "civetweb\include\civetweb.h"
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdbool.h>


#define MAX_LINE_LENGTH 1024

#define INITIAL_CAPACITY 10

// Function to get the column index by name
int get_column_index(char *header_line, const char *column_name) {
    char *token;
    int index = 0;

    token = strtok(header_line, ",");
    while (token != NULL) {
        if (strcmp(token, column_name) == 0) {
            return index;
        }
        token = strtok(NULL, ",");
        index++;
    }

    return -1;  // Column not found
}

// Function to check if a value is already in the list
int is_duplicate(char **values, int num_values, const char *value) {
    for (int i = 0; i < num_values; i++) {
        if (strcmp(values[i], value) == 0) {
            return 1;
        }
    }
    return 0;
}

// Function to extract all values of a specified column into a list
char **extract_column_values(const char *filename, const char *column_name, int *num_values) {
    FILE *file = fopen(filename, "r");
    if (!file) {
        perror("Could not open file");
        return NULL;
    }

    char line[MAX_LINE_LENGTH];
    char *token;
    int column_index;

    // Read the header line and find the column index
    if (fgets(line, MAX_LINE_LENGTH, file) == NULL) {
        perror("Could not read header line");
        fclose(file);
        return NULL;
    }
    column_index = get_column_index(line, column_name);
    if (column_index == -1) {
        printf("Column %s not found in the file.\n", column_name);
        fclose(file);
        return NULL;
    }

    // Allocate initial memory for the values list
    int capacity = INITIAL_CAPACITY;
    char **values = malloc(capacity * sizeof(char *));
    if (!values) {
        perror("Memory allocation failed");
        fclose(file);
        return NULL;
    }

    *num_values = 0;

    // Loop through each line in the file and extract the column values
    while (fgets(line, MAX_LINE_LENGTH, file)) {
        // Split the line into tokens
        token = strtok(line, ",");
        for (int i = 0; i < column_index; i++) {
            token = strtok(NULL, ",");
        }

        if (token) {
            // Remove trailing newline character
            token[strcspn(token, "\n")] = '\0';

            /// Check for duplicates before adding
            if (!is_duplicate(values, *num_values, token)) {
                // Store the value in the list
                if (*num_values >= capacity) {
                    capacity *= 2;
                    values = realloc(values, capacity * sizeof(char *));
                    if (!values) {
                        perror("Memory reallocation failed");
                        fclose(file);
                        return NULL;
                    }
                }
                values[*num_values] = strdup(token);
                (*num_values)++;
            }
        }
    }

    fclose(file);
    return values;
}

// Function to search for a row by ID in the CSV file
void search_csv_by_id(const char *filename, const char *search_id) {
    FILE *file = fopen(filename, "r");
    if (!file) {
        perror("Could not open file");
        return;
    }

    char line[MAX_LINE_LENGTH];
    char *token;
    char search[MAX_LINE_LENGTH];

    // Read and ignore the header line
    fgets(line, MAX_LINE_LENGTH, file);

    // Loop through each line in the file
    while (fgets(line, MAX_LINE_LENGTH, file)) {
        strcpy(search, line);
        // Split the line into tokens
        token = strtok(search, ",");
        
        // Check if the first token (ID) matches the search ID
        if (token && strcmp(token, search_id) == 0) {
            // Print the matching row
            printf("Found row: %s", line);
            fclose(file);
            return;
        }
    }

    printf("ID %s not found in the file.\n", search_id);
    fclose(file);
}


// Function to check if a row matches the search criteria
bool row_matches_search(const char *row, const char *category, const char *supplier) {
    char *token;
    char search[MAX_LINE_LENGTH];

    strcpy(search, row);
    // Split the line into tokens
    token = strtok(search, ",");
    
    // Check if the category matches
    if (token && strcmp(token, category) != 0) {
        return false;
    }

    // Split the line into tokens
    token = strtok(NULL, ",");

    // Check if the supplier matches
    if (token && strcmp(token, supplier) != 0) {
        return false;
    }

    return true;
}

// Function to load the data into an HTML table
void load_data_into_table(const char *filename, const char *category, const char *supplier) {
    FILE *file = fopen(filename, "r");
    if (!file) {
        perror("Could not open file");
        return;
    }

    char line[MAX_LINE_LENGTH];

    // Print the table header
    printf("<table>\n");
    if (fgets(line, MAX_LINE_LENGTH, file) != NULL) {
        printf("<tr>\n");
        char *token = strtok(line, ",");
        while (token != NULL) {
            printf("<th>%s</th>\n", token);
            token = strtok(NULL, ",");
        }
        printf("</tr>\n");
    }

    // Loop through each line in the file
    while (fgets(line, MAX_LINE_LENGTH, file)) {
        // Check if the row matches the search criteria
        if (row_matches_search(line, category, supplier)) {
            printf("<tr>\n");
            char *token = strtok(line, ",");
            while (token != NULL) {
                printf("<td>%s</td>\n", token);
                token = strtok(NULL, ",");
            }
            printf("</tr>\n");
        }
    }

    printf("</table>\n");

    fclose(file);
}



// Function to build the base HTML page
void build_base_html_page(const char *filename, const char *category, const char *supplier) {
    printf("<html>\n");
    printf("<head>\n");
    printf("<title>Costing Website</title>\n");
    printf("</head>\n");
    printf("<body>\n");

    printf("<form action=\"\" method=\"get\">\n");
    printf("<label for=\"category\">Category:</label>\n");
    printf("<select name=\"category\" id=\"category\">\n");
    // Add options for categories
    printf("<option value=\"\">All</option>\n");
    int num_categories;
    char **categories = extract_column_values(filename, "Category", &num_categories);
    if (categories == NULL) {
        perror("Failed to extract categories from the file.\n");
        return;
    }
    for (int i = 0; i < num_categories; i++) {
        printf("<option value=\"%s\">%s</option>\n", categories[i], categories[i]);
    }
    printf("</select>\n");

    printf("<label for=\"supplier\">Supplier:</label>\n");
    printf("<select name=\"supplier\" id=\"supplier\">\n");
    // Add options for suppliers
    printf("<option value=\"\">All</option>\n");
    int num_suppliers;
    char **suppliers = extract_column_values(filename, "Supplier", &num_suppliers);
    if (suppliers == NULL) {
        perror("Failed to extract suppliers from the file.\n");
        return;
    }
    for (int i = 0; i < num_suppliers; i++) {
        printf("<option value=\"%s\">%s</option>\n", suppliers[i], suppliers[i]);
    }
    printf("</select>\n");

    printf("<input type=\"submit\" value=\"Search\">\n");
    printf("</form>\n");

    // Load the data into the table
    load_data_into_table(filename, category, supplier);

    printf("</body>\n");
    printf("</html>\n");
}

int main() {
    const char *filename = "FSAE_A_CSVs/Materials.csv";
    const char *category = "";  // Default to empty category
    const char *supplier = "";  // Default to empty supplier

    // Build the base HTML page
    build_base_html_page(filename, category, supplier);

    return 0;
}