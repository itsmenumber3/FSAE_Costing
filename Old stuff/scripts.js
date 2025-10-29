
// Function to filter the table based on the three search criteria
function filterMaterialsTable() {
    let materialFilter = document.getElementById('searchMaterial').value.toLowerCase();
    let categoryFilter = document.getElementById('searchMaterialsCategory').value.toLowerCase();
    let supplierFilter = document.getElementById('searchMaterialsSupplier').value.toLowerCase();
    let rows = document.querySelectorAll('#materialsTable tr');
    rows.forEach(function(row) {
        let material = row.getAttribute('data-material');
        let category = row.getAttribute('data-category');
        let supplier = row.getAttribute('data-supplier');

        material = (material || '').toLowerCase();
        category = (category || '').toLowerCase();
        supplier = (supplier || '').toLowerCase();

        if ((material.includes(materialFilter) || !materialFilter) && (category.includes(categoryFilter) || !categoryFilter) && (supplier.includes(supplierFilter) || !supplierFilter)) {
            row.classList.remove('hidden');
        } else {
            row.classList.add('hidden');
        }
    
        
    });
}

// Attach event listeners to the search input fields
document.getElementById('searchMaterial').addEventListener('input', filterMaterialsTable);
document.getElementById('searchMaterialsCategory').addEventListener('change', filterMaterialsTable);
document.getElementById('searchMaterialsSupplier').addEventListener('change', filterMaterialsTable);


// Function to add row data to the selected list
function addToSelectedMaterialsTable(button) {
    let row = button.parentNode.parentNode; // Get the row that contains the button
    let material = row.getAttribute('data-material');
    let size1 = row.getAttribute('data-size1');
    let unit1 = row.getAttribute('data-unit1');
    let size2 = row.getAttribute('data-size2');
    let unit2 = row.getAttribute('data-unit2');
    let size3 = row.getAttribute('data-size3');
    let unit3 = row.getAttribute('data-unit3');
    let c1 = row.getAttribute('data-c1');
    let c2 = row.getAttribute('data-c2');
    let formula = row.getAttribute('data-formula');
    let cost = row.getAttribute('data-cost');

    let unitcost = "";
    if (cost != "[Needs Calculation]"){
        unitcost = cost;
    }
    
    // Create a new row for the selected table
    let selectedRow = document.createElement('tr');
    selectedRow.innerHTML = `
        <td><input type="number"></td>
        <td>${material}</td>
        <td><input type="string"></td>
        <td><input type="number" class="data-materialsize1" placeholder="${size1}"></td>
        <td>${unit1}</td>
        <td><input type="number" class="data-materialsize2" placeholder="${size2}"></td>
        <td>${unit2}</td>
        <td><input type="number" class="data-materialsize3" placeholder="${size3}"></td>
        <td>${unit3}</td>
        <td>${unitcost}</td>
        <td><input type="number" class="data-materialqty" value="1"></td>
        <td>${unitcost}</td>
        <td><button onclick="calculateMaterialCost(this)">Calculate</button></td>
        <td><button class="delete" onclick="deleteRow(this)">Delete Row</button></td>
    `;
    selectedRow.setAttribute('data-size1', size1);
    selectedRow.setAttribute('data-size2', size2);
    selectedRow.setAttribute('data-size3', size3);
    selectedRow.setAttribute('data-c1', c1);
    selectedRow.setAttribute('data-c2', c2);
    selectedRow.setAttribute('data-formula', formula);
    selectedRow.setAttribute('data-unitcost', cost);
    selectedRow.setAttribute('data-linecost', unitcost);

    // Add the new row to the selected table
    document.getElementById('SelectedMaterialsTable').querySelector('tbody').appendChild(selectedRow);
    
}

function calculateMaterialCost(button){
    let row = button.parentNode.parentNode;
    let unitcost = row.getAttribute('data-unitcost');
    let formula = row.getAttribute('data-formula');
    
    if (formula.length > 0){
        let formula = row.getAttribute('data-formula');
        let size1 = parseFloat(row.querySelector('.data-materialsize1').value);
        let size2 = parseFloat(row.querySelector('.data-materialsize2').value);
        let size3 = parseFloat(row.querySelector('.data-materialsize3').value);
        let c1 = parseFloat(row.getAttribute('data-c1'));
        let c2 = parseFloat(row.getAttribute('data-c2'));

        formula = formula.replace(/\[Size1\]/g, size1);
        formula = formula.replace(/\[Size2\]/g, size2);
        formula = formula.replace(/\[Size3\]/g, size3);
        formula = formula.replace(/\[C1\]/g, c1);
        formula = formula.replace(/\[C2\]/g, c2);
        formula = formula.replace(/\[Area\]/g, size1);
        formula = formula.replace(/\[Length\]/g, size2);
        formula = formula.replace(/\[Density\]/g, size3);

        unitcost = eval(formula).toFixed(2);
        
        row.querySelector('td:nth-child(10)').innerText = unitcost;
        row.setAttribute('data-unitcost', unitcost);
    }

    let quantity = parseFloat(row.querySelector('.data-materialqty').value);
    unitcost = parseFloat(unitcost);

    let linecost = (quantity * unitcost).toFixed(2);
    row.querySelector('td:nth-child(12)').innerText = linecost;
    row.setAttribute('data-linecost', linecost);
    
}

function deleteRow(button){
    let row = button.parentNode.parentNode;
    row.remove();
}


// Function to filter the table based on the two search criteria for processes
function filterProcessesTable() {
    let processFilter = document.getElementById('searchProcess').value.toLowerCase();
    let categoryFilter = document.getElementById('searchProcessesCategory').value.toLowerCase();
    let rows = document.querySelectorAll('#processesTable tr');
    rows.forEach(function(row) {
        let process = row.getAttribute('data-process');
        let category = row.getAttribute('data-category');

        process = (process || '').toLowerCase();
        category = (category || '').toLowerCase();

        if ((process.includes(processFilter) || !processFilter) && (category.includes(categoryFilter) || !categoryFilter)) {
            row.classList.remove('hidden');
        } else {
            row.classList.add('hidden');
        }
    
        
    });
}

// Attach event listeners to the search input fields
document.getElementById('searchProcess').addEventListener('input', filterProcessesTable);
document.getElementById('searchProcessesCategory').addEventListener('change', filterProcessesTable);


// Function to add row data to the selected list
function addToSelectedProcessesTable(button) {
    let row = button.parentNode.parentNode; // Get the row that contains the button
    let process = row.getAttribute('data-process');
    let unitcost = row.getAttribute('data-unitcost');
    let unit = row.getAttribute('data-unit');
    let multiplier = row.getAttribute('data-processmultiplier');


    
    // Create a new row for the selected table
    let selectedRow = document.createElement('tr');
    selectedRow.innerHTML = `
        <td><input type="number"></td>
        <td>${process}</td>
        <td><input type="string"></td>
        <td>${unitcost}</td>
        <td>${unit}</td>
        <td>
            <select name="process_multipler" id="processesMultiplier">
                <option value="None" data-category="General" data-multipliervalue="1">None</option>
                <option value="Assemble - Length > 0.5m" data-category="Assembly" data-multipliervalue="1.25">Assemble - Length &gt; 0.5m</option>
                <option value="Disassemble" data-category="Assembly" data-multipliervalue="0.8">Disassemble</option>
                <option value="Fastener Engagement Length > 2D" data-category="Fastener Installation" data-multipliervalue="1.25">Fastener Engagement Length &gt; 2D</option>
                <option value="Fastener Engagement Length > 4D" data-category="Fastener Installation" data-multipliervalue="1.5">Fastener Engagement Length &gt; 4D</option>
                <option value="Machine - Hole Length >= 4D" data-category="Drilling/ Tapping" data-multipliervalue="1.5">Machine - Hole Length &gt;= 4D</option>
                <option value="Machine - Hole Length >= 8D" data-category="Drilling/ Tapping" data-multipliervalue="3">Machine - Hole Length &gt;= 8D</option>
                <option value="Material  - Composite" data-category="Material Machining / Forming" data-multipliervalue="2">Material  - Composite</option>
                <option value="Material - Aluminum" data-category="Material Machining / Forming" data-multipliervalue="1">Material - Aluminum</option>
                <option value="Material - Brass" data-category="Material Machining / Forming" data-multipliervalue="0.8">Material - Brass</option>
                <option value="Material - Bronze" data-category="Material Machining / Forming" data-multipliervalue="1.33">Material - Bronze</option>
                <option value="Material - Cast Iron" data-category="Material Machining / Forming" data-multipliervalue="2.5">Material - Cast Iron</option>
                <option value="Material - Foam" data-category="Material Machining / Forming" data-multipliervalue="0.33">Material - Foam</option>
                <option value="Material - Inconel" data-category="Material Machining / Forming" data-multipliervalue="4">Material - Inconel</option>
                <option value="Material - Magnesium" data-category="Material Machining / Forming" data-multipliervalue="0.8">Material - Magnesium</option>
                <option value="Material - MMC" data-category="Material Machining / Forming" data-multipliervalue="4.25">Material - MMC</option>
                <option value="Material - Nickel" data-category="Material Machining / Forming" data-multipliervalue="1.33">Material - Nickel</option>
                <option value="Material - Plastic" data-category="Material Machining / Forming" data-multipliervalue="0.5">Material - Plastic</option>
                <option value="Material - Stainless Steel" data-category="Material Machining / Forming" data-multipliervalue="3.75">Material - Stainless Steel</option>
                <option value="Material - Steel" data-category="Material Machining / Forming" data-multipliervalue="3">Material - Steel</option>
                <option value="Material - Titanium" data-category="Material Machining / Forming" data-multipliervalue="3.65">Material - Titanium</option>
                <option value="Material - Wood (Hard or soft)" data-category="Material Machining / Forming" data-multipliervalue="0.5">Material - Wood (Hard or soft)</option>
                <option value="Repeat 2" data-category="Process Repetition" data-multipliervalue="2">Repeat 2</option>
                <option value="Repeat 3" data-category="Process Repetition" data-multipliervalue="3">Repeat 3</option>
                <option value="Repeat 4" data-category="Process Repetition" data-multipliervalue="4">Repeat 4</option>
                <option value="Repeat 5" data-category="Process Repetition" data-multipliervalue="5">Repeat 5</option>
                <option value="Repeat 6" data-category="Process Repetition" data-multipliervalue="6">Repeat 6</option>
                <option value="Repeat 7" data-category="Process Repetition" data-multipliervalue="7">Repeat 7</option>
                <option value="Repeat 8" data-category="Process Repetition" data-multipliervalue="8">Repeat 8</option>
                <option value="Repeat 9" data-category="Process Repetition" data-multipliervalue="9">Repeat 9</option>
                <option value="Repeat 10" data-category="Process Repetition" data-multipliervalue="10">Repeat 10</option>
                <option value="Repeat 11" data-category="Process Repetition" data-multipliervalue="11">Repeat 11</option>
                <option value="Repeat 12" data-category="Process Repetition" data-multipliervalue="12">Repeat 12</option>
                <option value="Repeat 13" data-category="Process Repetition" data-multipliervalue="13">Repeat 13</option>
                <option value="Repeat 14" data-category="Process Repetition" data-multipliervalue="14">Repeat 14</option>
                <option value="Repeat 15" data-category="Process Repetition" data-multipliervalue="15">Repeat 15</option>
                <option value="Repeat 16" data-category="Process Repetition" data-multipliervalue="16">Repeat 16</option>
                <option value="Repeat 17" data-category="Process Repetition" data-multipliervalue="17">Repeat 17</option>
                <option value="Repeat 18" data-category="Process Repetition" data-multipliervalue="18">Repeat 18</option>
                <option value="Repeat 19" data-category="Process Repetition" data-multipliervalue="19">Repeat 19</option>
                <option value="Repeat 20" data-category="Process Repetition" data-multipliervalue="20">Repeat 20</option>
                <option value="Repeat 21" data-category="Process Repetition" data-multipliervalue="21">Repeat 21</option>
                <option value="Repeat 22" data-category="Process Repetition" data-multipliervalue="22">Repeat 22</option>
                <option value="Repeat 23" data-category="Process Repetition" data-multipliervalue="23">Repeat 23</option>
                <option value="Repeat 24" data-category="Process Repetition" data-multipliervalue="24">Repeat 24</option>
                <option value="Repeat 25" data-category="Process Repetition" data-multipliervalue="25">Repeat 25</option>
                <option value="Repeat 26" data-category="Process Repetition" data-multipliervalue="26">Repeat 26</option>
                <option value="Repeat 27" data-category="Process Repetition" data-multipliervalue="27">Repeat 27</option>
                <option value="Repeat 28" data-category="Process Repetition" data-multipliervalue="28">Repeat 28</option>
                <option value="Repeat 29" data-category="Process Repetition" data-multipliervalue="29">Repeat 29</option>
                <option value="Repeat 30" data-category="Process Repetition" data-multipliervalue="30">Repeat 30</option>
            </select>
            </td>
        <td></td>
        <td><input type="number" class="data-processqty" value="1"></td>
        <td>${unitcost}</td>
        <td><button onclick="calculateProcessCost(this)">Calculate</button></td>
        <td><button class="delete" onclick="deleteRow(this)">Delete Row</button></td>
    `;
    selectedRow.setAttribute('data-multiplier', multiplier);
    selectedRow.setAttribute('data-multiplierval', 0)
    selectedRow.setAttribute('data-unitcost', unitcost);
    selectedRow.setAttribute('data-linecost', unitcost);

    // Add the new row to the selected table
    document.getElementById('SelectedProcessesTable').querySelector('tbody').appendChild(selectedRow);
    
}

function calculateProcessCost(button) {
    let row = button.parentNode.parentNode;
    let unitcost = row.getAttribute('data-unitcost');
    let rowCategory = row.getAttribute('data-multiplier');
    let qty = row.querySelector('.data-processqty').value;
    let value = row.querySelector('#processesMultiplier').selectedOptions[0].getAttribute('data-multipliervalue');
    let category = row.querySelector('#processesMultiplier').selectedOptions[0].getAttribute('data-category');
    if ((rowCategory == "Assembly") || (rowCategory == "Fastener Installation") || (rowCategory == "Material Machining / Forming")){
        if (rowCategory == category) {
            let lineCost = (unitcost * qty * value).toFixed(2);
            row.querySelector('td:nth-child(7)').innerText = value;
            row.querySelector('td:nth-child(9)').innerText = lineCost;
            row.setAttribute('data-multiplierval', value);
            row.setAttribute('data-linecost', lineCost);
        } else {
            console.error('Row Multiplier does not match');                    
        }
    } else {
        if ((category != "Assembly") || (category != "Fastener Installation") || (category != "Material Machining / Forming")) {
            let lineCost = (unitcost * qty * value).toFixed(2);
            row.querySelector('td:nth-child(7)').innerText = value;
            row.querySelector('td:nth-child(9)').innerText = lineCost;
            row.setAttribute('data-multiplierval', value);
            row.setAttribute('data-linecost', lineCost);
        }
        else{
            console.error('Chosen multiplier does not match');
        }
    }
}


// Function to filter the table based on the three search criteria
function filterFastenersTable() {
    let fastenerFilter = document.getElementById('searchFastener').value.toLowerCase();
    let categoryFilter = document.getElementById('searchFastenersCategory').value.toLowerCase();
    let rows = document.querySelectorAll('#fastenersTable tr');
    rows.forEach(function(row) {
        let fastener = row.getAttribute('data-fastener');
        let category = row.getAttribute('data-category');

        fastener = (fastener || '').toLowerCase();
        category = (category || '').toLowerCase();

        if ((fastener.includes(fastenerFilter) || !fastenerFilter) && (category.includes(categoryFilter) || !categoryFilter)) {
            row.classList.remove('hidden');
        } else {
            row.classList.add('hidden');
        }  
    });
}

// Attach event listeners to the search input fields
document.getElementById('searchFastener').addEventListener('input', filterFastenersTable);
document.getElementById('searchFastenersCategory').addEventListener('change', filterFastenersTable);



// Function to add row data to the selected list
function addToSelectedFastenersTable(button) {
    let row = button.parentNode.parentNode; // Get the row that contains the button
    let fastener = row.getAttribute('data-fastener');
    let size1 = row.getAttribute('data-size1');
    let unit1 = row.getAttribute('data-unit1');
    let size2 = row.getAttribute('data-size2');
    let unit2 = row.getAttribute('data-unit2');
    let c1 = row.getAttribute('data-c1');
    let c2 = row.getAttribute('data-c2');
    let formula = row.getAttribute('data-formula');
    let cost = row.getAttribute('data-cost');

    let unitcost = "";
    if (cost != "[Needs Calculation]"){
        unitcost = cost;
    }
    
    // Create a new row for the selected table
    let selectedRow = document.createElement('tr');
    selectedRow.innerHTML = `
        <td><input type="number"></td>
        <td>${fastener}</td>
        <td><input type="string"></td>
        <td><input type="number" class="data-fastenersize1" placeholder="${size1}"></td>
        <td>${unit1}</td>
        <td><input type="number" class="data-fastenersize2" placeholder="${size2}"></td>
        <td>${unit2}</td>
        <td>${unitcost}</td>
        <td><input type="number" class="data-fastenerqty" value="1"></td>
        <td>${unitcost}</td>
        <td><button onclick="calculateFastenerCost(this)">Calculate</button></td>
        <td><button class="delete" onclick="deleteRow(this)">Delete Row</button></td>
    `;
    selectedRow.setAttribute('data-size1', size1);
    selectedRow.setAttribute('data-size2', size2);
    selectedRow.setAttribute('data-c1', c1);
    selectedRow.setAttribute('data-c2', c2);
    selectedRow.setAttribute('data-formula', formula);
    selectedRow.setAttribute('data-unitcost', cost);
    selectedRow.setAttribute('data-linecost', unitcost);

    // Add the new row to the selected table
    document.getElementById('SelectedFastenersTable').querySelector('tbody').appendChild(selectedRow);
    
}

function calculateFastenerCost(button){
    let row = button.parentNode.parentNode;
    let unitcost = row.getAttribute('data-unitcost');
    let formula = row.getAttribute('data-formula');
    
    if (formula.length > 0){
        let size1 = parseFloat(row.querySelector('.data-fastenersize1').value);
        let size2 = parseFloat(row.querySelector('.data-fastenersize2').value);
        let c1 = parseFloat(row.getAttribute('data-c1'));
        let c2 = parseFloat(row.getAttribute('data-c2'));

        formula = formula.replace(/\[Size1\]/g, size1);
        formula = formula.replace(/\[Size2\]/g, size2);
        formula = formula.replace(/\[C1\]/g, c1);
        formula = formula.replace(/\[C2\]/g, c2);

        unitcost = eval(formula).toFixed(2);
        
        row.querySelector('td:nth-child(8)').innerText = unitcost;
        row.setAttribute('data-unitcost', unitcost);
    }

    let quantity = parseFloat(row.querySelector('.data-fastenerqty').value);
    unitcost = parseFloat(unitcost);

    let linecost = (quantity * unitcost).toFixed(2);
    row.querySelector('td:nth-child(10)').innerText = linecost;
    row.setAttribute('data-linecost', linecost);
    
}

// Function to filter the table based on the three search criteria
function filterToolingsTable() {
    let toolingFilter = document.getElementById('searchTooling').value.toLowerCase();
    let categoryFilter = document.getElementById('searchToolingsCategory').value.toLowerCase();
    let rows = document.querySelectorAll('#toolingTable tr');
    rows.forEach(function(row) {
        let tooling = row.getAttribute('data-tool');
        let category = row.getAttribute('data-category');

        tooling = (tooling || '').toLowerCase();
        category = (category || '').toLowerCase();

        if ((tooling.includes(toolingFilter) || !toolingFilter) && (category.includes(categoryFilter) || !categoryFilter)) {
            row.classList.remove('hidden');
        } else {
            row.classList.add('hidden');
        }  
    });
}

// Attach event listeners to the search input fields
document.getElementById('searchTooling').addEventListener('input', filterToolingsTable);
document.getElementById('searchToolingsCategory').addEventListener('change', filterToolingsTable);



// Function to add row data to the selected list
function addToSelectedToolingTable(button) {
    let row = button.parentNode.parentNode; // Get the row that contains the button
    let tooling = row.getAttribute('data-tool');
    let category = row.getAttribute('data-category');
    let unit1 = row.getAttribute('data-unit1');
    let unit2 = row.getAttribute('data-unit2');
    let c1 = row.getAttribute('data-c1');
    let c2 = row.getAttribute('data-c2');
    let formula = row.getAttribute('data-formula');
    let cost = row.getAttribute('data-cost');

    let unitcost = "";
    let PVF = 3000;
    let size1 = 0;
    let size2 = 0;
    if (cost != "[Needs Calculation]"){
        unitcost = cost;
    }
    if (category == "Composites"){
        PVF = 120;
    }
    
    // Create a new row for the selected table
    let selectedRow = document.createElement('tr');
    selectedRow.innerHTML = `
        <td><input type="number"></td>
        <td>${tooling}</td>
        <td><input type="string"></td>
        <td><input class="data-fracincl" type="text" value="1"></td>
        <td>${PVF}</td>
        <td><input type="number" class="data-toolingsize1" placeholder="${size1}"></td>
        <td>${unit1}</td>
        <td><input type="number" class="data-toolingsize2" placeholder="${size2}"></td>
        <td>${unit2}</td>
        <td>${unitcost}</td>
        <td><input type="number" class="data-toolingqty" value="1"></td>
        <td>${unitcost}</td>
        <td><button onclick="calculateToolingCost(this)">Calculate</button></td>
        <td><button class="delete" onclick="deleteRow(this)">Delete Row</button></td>
    `;
    selectedRow.setAttribute('data-size1', size1);
    selectedRow.setAttribute('data-size2', size2);
    selectedRow.setAttribute('data-c1', c1);
    selectedRow.setAttribute('data-c2', c2);
    selectedRow.setAttribute('data-formula', formula);
    selectedRow.setAttribute('data-unitcost', cost);
    selectedRow.setAttribute('data-linecost', unitcost);
    selectedRow.setAttribute('data-PVF', PVF);

    // Add the new row to the selected table
    document.getElementById('SelectedToolingTable').querySelector('tbody').appendChild(selectedRow);
    
}

function calculateToolingCost(button){
    let row = button.parentNode.parentNode;
    let unitcost = row.getAttribute('data-unitcost');
    let formula = row.getAttribute('data-formula');
    
    if (formula.length > 0){
        let size1 = parseFloat(row.querySelector('.data-toolingsize1').value);
        let size2 = parseFloat(row.querySelector('.data-toolingsize2').value);
        let c1 = parseFloat(row.getAttribute('data-c1'));
        let c2 = parseFloat(row.getAttribute('data-c2'));

        formula = formula.replace(/\[Size1\]/g, size1);
        formula = formula.replace(/\[Size2\]/g, size2);
        formula = formula.replace(/\[C1\]/g, c1);
        formula = formula.replace(/\[C2\]/g, c2);

        unitcost = eval(formula).toFixed(2);
        
        row.querySelector('td:nth-child(10)').innerText = unitcost;
        row.setAttribute('data-unitcost', unitcost);
    }

    let quantity = parseFloat(row.querySelector('.data-toolingqty').value);
    let fracIncl = parseFloat(row.querySelector('.data-fracincl').value);
    let PVF = parseFloat(row.getAttribute('data-PVF'));

    let linecost = ((quantity * parseFloat(unitcost) * fracIncl)/PVF).toFixed(2);
    row.querySelector('td:nth-child(12)').innerText = linecost;
    row.setAttribute('data-linecost', linecost);
    
}

document.addEventListener('DOMContentLoaded', function () {
    const selectedTableContainers = document.querySelectorAll('.selected-table-container tbody');
    selectedTableContainers.forEach(container => {
        new Sortable(container, {
            animation: 150,
            ghostClass: 'sortable-ghost',
            handle: 'td',
            draggable: 'tr',
            onEnd: function (evt) {
                console.log('Item moved:', evt.item);
            },
        });
    });
});

function tableToCSV(table) {
    var rows = table.querySelectorAll('tr');
    var csvData = [];
    var excludeColumns = [];
    var lastColumnIndex = -1;
    var subtotal = 0;
    var isNumericColumn = true;

    rows.forEach(function(row, rowIndex) {
        var cols = row.querySelectorAll('th, td');
        var rowData = [];
        
        cols.forEach(function(col, colIndex) {
            // For the header row, determine which columns to exclude and find last column index
            if (rowIndex === 0) {
                if (col.innerText.toLowerCase() === "update" || col.innerText.toLowerCase() === "delete") {
                    excludeColumns.push(colIndex);
                } else {
                    lastColumnIndex = colIndex; // Assume last column if not excluded
                }
            }

            // Handle inputs and selects inside cells
            var cellValue = '';
            var inputElement = col.querySelector('input');
            var selectElement = col.querySelector('select');

            if (inputElement) {
                cellValue = inputElement.value;
            } else if (selectElement) {
                cellValue = selectElement.value;
            } else {
                cellValue = col.innerText;
            }

            // If it's the last column and not header, check if numeric and accumulate subtotal
            if (colIndex === lastColumnIndex && rowIndex > 0) {
                var numericValue = parseFloat(cellValue);
                if (!isNaN(numericValue)) {
                    cellValue = numericValue = parseFloat(numericValue.toFixed(2));
                    subtotal += numericValue;
                } else {
                    isNumericColumn = false;
                }
            }

            // Exclude the specified columns
            if (!excludeColumns.includes(colIndex)) {
                rowData.push('"' + cellValue + '"'); // Enclose in quotes to handle commas
            }
        });

        csvData.push(rowData.join(',')); // Join columns with a comma
    });

    // Add subtotal row if the last column is numeric
    if (isNumericColumn && lastColumnIndex !== -1) {
        var subtotalRow = new Array(lastColumnIndex - 1).fill('');
        subtotalRow.push('"Subtotal"'); // Insert "Subtotal" in the column before the numeric value
        subtotalRow.push('"' + subtotal + '"'); // Insert the subtotal value in the last column
        csvData.push(subtotalRow.join(','));
    }

    return { csvData: csvData.join('\n'), subtotal: subtotal }; // Return both csvData and subtotal
}

function exportTablesToCSV() {
    var csvContent = '';
    var tempContent = '';
    var tableContainers = document.querySelectorAll('.selected-table-container');
    var selectedSystemElement = document.getElementById('system');
    let systemText = selectedSystemElement.options[selectedSystemElement.selectedIndex].text;
    let system = document.getElementById('system').value;
    let assembly = document.getElementById('assembly').value;
    let part = document.getElementById('part').value;
    let partNumber = document.getElementById('partNumber').value;
    let revision = document.getElementById('revision').value.toUpperCase();
    let details = document.getElementById('details').value;
    let quantity = document.getElementById('quantity').value;
    var partcost = 0;

    csvContent += 'University' + ',' + 'University of Canterbury' + '\n';
    csvContent += 'Entry No.' + ',' + 'E13' + '\n';
    csvContent += 'System' + ',' + systemText + '\n';
    csvContent += 'Assembly' + ',' + assembly + '\n';
    csvContent += 'Part' + ',' + part + '\n';
    csvContent += 'Part No.' + ',' + partNumber + '\n';
    csvContent += 'Revision' + ',' + revision + '\n';
    csvContent += 'Details' + ',' + details + '\n';
    
    
    tableContainers.forEach(function(container, index) {
        var table = container.querySelector('table');
        if (table) {
            var { csvData, subtotal } = tableToCSV(table);
            tempContent += csvData + '\n\n'; // Add CSV content from each table
            partcost += subtotal;
        }
    });

    csvContent += 'Part Cost' + ',' + partcost + '\n';
    csvContent += 'Quantity' + ',' + quantity + '\n';
    csvContent += 'Extended Cost' + ',' + partcost*quantity + '\n';
    csvContent += '\n';
    csvContent += tempContent;

    var filename = '';
    filename += system + '_' + partNumber + '_' + revision + '.csv';

    // Create a Blob with the CSV data
    var blob = new Blob([csvContent], { type: 'text/csv;charset=utf-8;' });
    var link = document.createElement("a");
    var url = URL.createObjectURL(blob);

    link.setAttribute("href", url);
    link.setAttribute("download", filename);
    link.style.visibility = 'hidden';
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
}