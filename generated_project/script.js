// Function to retrieve input values
function getInputValues() {
    const num1 = parseFloat(document.getElementById("num1").value);
    const num2 = parseFloat(document.getElementById("num2").value);
    const operation = document.getElementById("operation").value;
    return { num1, num2, operation };
}

// Function to perform calculation
function performCalculation(num1, num2, operation) {
    let result;
    switch (operation) {
        case "add":
            result = num1 + num2;
            break;
        case "subtract":
            result = num1 - num2;
            break;
        case "multiply":
            result = num1 * num2;
            break;
        case "divide":
            if (num2 !== 0) {
                result = num1 / num2;
            } else {
                result = "Error: Division by zero";
            }
            break;
        default:
            result = "Error: Invalid operation";
    }
    return result;
}

// Function to display result
function displayResult(result) {
    document.getElementById("result").innerText = result;
}

// Function to clear input fields and result
function clearInputFields() {
    document.getElementById("num1").value = "";
    document.getElementById("num2").value = "";
    document.getElementById("operation").value = "";
    displayResult("");
}

// Add event listener to calculate button
document.getElementById("calculate-btn").addEventListener("click", (e) => {
    e.preventDefault();
    const { num1, num2, operation } = getInputValues();
    if (isNaN(num1) || isNaN(num2) || operation === "") {
        displayResult("Error: Invalid input");
    } else {
        const result = performCalculation(num1, num2, operation);
        displayResult(result);
    }
});

// Add event listener to clear button
document.getElementById("clear-btn").addEventListener("click", () => {
    clearInputFields();
});