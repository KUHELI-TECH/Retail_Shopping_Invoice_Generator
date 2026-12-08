# Retail Shopping Invoice Generator Using Python

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/File%20Handling-TXT-green" />
  <img src="https://img.shields.io/badge/Project-Python%20Mini%20Project-orange" />
</p>

<p align="center">
  <b>A Simple Console-Based Retail Shopping Invoice Generation Application</b><br>
  Developed using Python
</p>

## Python Mini Project

| **Field** | **Details** |
|---|---|
| **Department** | Electrical Engineering |
| **Institute** | Dr. B. C. Roy Engineering College, Durgapur |
| **Laboratory** | Python Programming Laboratory |
| **Laboratory Code** | EE - 394 |
| **Lab Instructor** | Kingsuk Majumdar, Ph.D. (Engg.) |
| **STA** | Mr. Rathin Roy |

## Team Members

| **Sl. No.** | **Student Name** | **University Roll Number** | **Dept.** |
|---:|---|---|---|
| 1 | Himanshu Ghosh | 120016254014 | EE |
| 2 | Indrajit Maji | 120016254015 | EE |
| 3 | Joydeb Hazra | 120016254016 | EE |
| 4 | Koushani Bose | 120016254017 | EE |
| 5 | Kuheli Gayen | 120016254018 | EE |

## 📌 Project Description

The **Retail Shopping Invoice Generator** is a simple, console-based Python application designed to generate a shopping invoice for a retail store. It accepts customer information and details of the purchased items, calculates the total cost, applies a discount, calculates GST, and determines the final bill amount.

After completing the calculations, the program saves the invoice details in a text file named `invoice.txt`. The project demonstrates the use of Python input/output operations, loops, arithmetic calculations, string formatting, the `datetime` module, and file handling.

## 🔗 Problem Statement

Preparing shopping bills manually can be time-consuming and may lead to calculation errors, especially when a customer purchases multiple items. Calculating item amounts, applying discounts, adding GST, and preparing a final invoice separately can make the billing process less convenient.

This project provides a basic automated solution that accepts shopping details, performs the required billing calculations, and generates a text-based invoice for the customer.

## ⚙️ Algorithm

**STEP-1:** Import the `date` class from Python's `datetime` module.

**STEP-2:** Display the retail store heading.

**STEP-3:** Accept the customer's name and the total number of items purchased.

**STEP-4:** Initialise the total amount to zero and create an invoice string.

**STEP-5:** Add the customer's name and the current date to the invoice.

**STEP-6:** Use a `for` loop to accept the name, quantity, and price of each item.

**STEP-7:** Calculate each item's amount by multiplying its quantity by its price, and add the amount to the running total.

**STEP-8:** Add each item's details and calculated amount to the invoice.

**STEP-9:** Accept the discount percentage and GST percentage from the user.

**STEP-10:** Calculate the discount amount and subtract it from the total to obtain the discounted subtotal.

**STEP-11:** Calculate GST on the discounted subtotal and add it to determine the final bill.

**STEP-12:** Add the subtotal, discount, GST, final bill, and thank-you message to the invoice.

**STEP-13:** Open `invoice.txt` in write mode and save the complete invoice.

**STEP-14:** Display the invoice-generation success message and the final bill amount.

## 📂 Project Directory Structure

```text
Retail-Shopping-Invoice-Generator/
├── README.md
├── main.py
├── invoice.txt             # generated after the program runs
├── screenshots/
│   ├── Main Menu.png
│   ├── Entering Customer Details.png
│   ├── Entering Item Details.png
│   └── Generated Invoice.png
├── docs/
│   └── Project_Report.pdf
└── LICENSE
```

The `invoice.txt` file is generated in the program's current working directory when the program is executed. The screenshots and project report folders are suggested documentation folders; add them if those materials are available.

## Software Requirements and Dependencies

- Python 3.x.
- Python standard-library module: `datetime`.
- A text editor or Python IDE, such as IDLE, Visual Studio Code, or PyCharm.
- No third-party Python packages are required.

## Installation and Execution

1. Install Python 3 on your computer.
2. Download or copy the project folder to your computer.
3. Open a terminal or command prompt in the project directory.
4. Check the Python installation:

   ```bash
   python --version
   ```

5. Run the program:

   ```bash
   python main.py
   ```

   On some systems, use:

   ```bash
   python3 main.py
   ```

6. Enter the customer name, number of items, and the details requested for each item.
7. Enter the discount and GST percentages.
8. After successful execution, find the generated `invoice.txt` file in the current working directory.

No `pip install` command is required because the program uses only Python's standard library.

## Main Program Components

The supplied source code is written as a straight-line program rather than being divided into user-defined functions.

| **Component** | **Purpose** |
|---|---|
| `from datetime import date` | Imports the `date` class to obtain the current date. |
| Customer input | Accepts the customer's name and number of purchased items. |
| Invoice initialisation | Creates the initial invoice text and sets the running total to zero. |
| `for` loop | Repeats the item-entry process for the number of items entered by the user. |
| Item amount calculation | Calculates each item's amount using quantity multiplied by price. |
| Discount calculation | Calculates the discount amount and discounted subtotal. |
| GST calculation | Calculates GST on the discounted subtotal. |
| Final bill calculation | Adds GST to the discounted subtotal. |
| File handling | Writes the completed invoice to `invoice.txt`. |
| Final output | Displays a success message and the final bill amount. |

## Sample Output Screenshots

Add genuine screenshots captured while running the application. The following headings indicate useful screenshots to include.

### 1. Program heading and customer details

![Program heading and customer details](screenshots/1.%20Main%20Menu.png)

This screenshot should show the retail store heading and the prompts for entering the customer's name and the number of purchased items.

### 2. Entering item details

![Entering item details](screenshots/2.%20Entering%20Item%20Details.png)

This screenshot should show the item-entry process, including the item name, quantity, and price for each purchased item.

### 3. Discount, GST, and final bill

![Bill calculation](screenshots/3.%20Bill%20Calculation.png)

This screenshot should show the discount percentage and GST percentage entered by the user, followed by the invoice-generation confirmation and final bill amount.

### 4. Generated invoice file

![Generated invoice](screenshots/4.%20Generated%20Invoice.png)

This screenshot should show the contents of `invoice.txt`, including the customer details, date, purchased items, subtotal, discount, GST, final bill, and thank-you message.

*Replace these image paths with the actual screenshot filenames and include the screenshots in the `screenshots/` folder. The image placeholders will not display until the files are added.*

## Individual Contribution of Team Members

Although this project was assigned as a group project, the actual development work was completed independently by **Kushal Sarkar**. The other listed group members did not contribute to the programming, implementation, testing, or documentation of this project.

| **S. No.** | **Name** | **Contribution** |
|:---:|:---|:---|
| 1 | Kushal Sarkar | Completed the project independently, including program development, billing calculations, discount and GST implementation, invoice generation, file handling, testing, and project documentation. |
| 2 | Nayan Ghosh | No Contribution |
| 3 | Nilay Dey | No Contribution |
| 4 | Pawan Kumar | No Contribution |
| 5 | Pritish Ghosh | No Contribution |

The project may have been assigned as a group task, but all the work involved in its completion was carried out independently by Kushal Sarkar through individual effort and hard work.

## Testing and Validation

The following test cases can be used to check the program's main operations. Record the actual results after running the program with each test input.

| **Sl. No.** | **Test Case** | **Expected Behaviour** |
|:---:|---|---|
| 1 | Enter a customer name and a valid number of items | The program accepts the customer details. |
| 2 | Enter details for one item | The program calculates quantity × price. |
| 3 | Enter details for multiple items | The program processes each item using the loop and adds the amounts. |
| 4 | Enter a discount percentage of 0 | No discount is deducted. |
| 5 | Enter a valid discount percentage | The discount amount is calculated and deducted from the total. |
| 6 | Enter a GST percentage of 0 | No GST is added. |
| 7 | Enter a valid GST percentage | GST is calculated on the discounted subtotal. |
| 8 | Complete the billing process | The final bill is calculated and displayed. |
| 9 | Check the invoice file after execution | `invoice.txt` is created or overwritten with the invoice details. |
| 10 | Check the invoice date | The current date is included in the invoice. |

### Testing Notes

The supplied program implements the main invoice-generation workflow. It does not include comprehensive validation for non-numeric input, negative quantities, negative prices, negative discount or GST percentages, or an invalid number of items. These cases should be tested carefully and may require additional validation in a future version.

## Limitations

- The application uses a command-line interface rather than a graphical user interface.
- The program does not maintain a database of customers or previous invoices.
- The invoice is saved as a plain text file.
- The program uses write mode (`"w"`), so a new run overwrites the previous `invoice.txt` file.
- Input validation is limited.
- The program does not include a facility to search, edit, or retrieve previously generated invoices.
- The program does not automatically print the invoice.

## Future Scope

- Develop a graphical user interface for easier operation.
- Add stronger validation for customer and item inputs.
- Store multiple invoices using unique invoice numbers.
- Add customer contact details and payment information.
- Generate invoices in PDF format.
- Add options to view, search, and retrieve previous invoices.
- Add a facility to print invoices directly.

## References

- Python Software Foundation. `datetime` — Basic date and time types. Python 3 Documentation. Available at: https://docs.python.org/3/library/datetime.html
- Python Software Foundation. `Built-in Functions` — `input()` and `print()`. Python 3 Documentation. Available at: https://docs.python.org/3/library/functions.html
- Python Software Foundation. `Reading and Writing Files`. Python 3 Documentation. Available at: https://docs.python.org/3/tutorial/inputoutput.html

## ACKNOWLEDGEMENT

I would like to express my sincere gratitude to our Lab Instructor, **Kingsuk Majumdar, Ph.D. (Engg.)**, and STA, **Mr. Rathin Roy**, along with the Department of Electrical Engineering, **Dr. B. C. Roy Engineering College, Durgapur**, for providing the opportunity to complete this Python Mini Project.

I would also like to acknowledge the academic guidance and laboratory support provided during the project. Although the project was assigned as a group activity, the complete implementation and documentation were carried out independently by me.

## Conclusion

The Retail Shopping Invoice Generator demonstrates how Python can be used to automate a basic retail billing process. It combines user input, loops, arithmetic operations, date handling, string operations, and file handling to prepare and save a shopping invoice.

Although this project was assigned as a group project, none of the other group members contributed to its development. The entire programming, implementation, testing, and documentation work was completed independently by **Kushal Sarkar** through personal effort, dedication, and hard work. Therefore, while the assignment was officially a group project, its actual completion was an individual effort.

<br>

<p align="center">
  ⭐ <b>Thank You</b> ⭐
  <br><br>
  <b>| Department of Electrical Engineering | Dr. B. C. Roy Engineering College, Durgapur | Retail Shopping Invoice Generator | © 2026 |</b>
</p>
