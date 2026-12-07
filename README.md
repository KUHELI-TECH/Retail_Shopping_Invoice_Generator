RETAIL SHOPPING INVOICE GENERATOR

Project Description

The Retail Shopping Invoice Generator is a simple Python-based project that generates shopping bills automatically.

It calculates the total price, discount, GST and final bill amount. It also saves the invoice in a text file.

Problem Statement

Preparing shopping bills manually takes time and may cause calculation errors. This project provides a simple Python-based solution to generate invoices automatically and calculate the total amount, discount, GST and final bill.

Objectives

- To generate shopping invoices easily.
- To calculate the total price of items.
- To calculate discount and GST.
- To save the invoice in a text file.

Features

- Customer name input
- Multiple item entry
- Automatic total calculation
- Discount calculation
- GST calculation
- Invoice generation
- Save invoice as a text file

Software Requirements

- Python 3
- Visual Studio Code
- Windows Operating System

How to Run

1. Install Python 3.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run the following command:

python main.py

5. Enter the customer name and number of items.
6. Enter item name, quantity and price.
7. Enter discount and GST percentage.
8. The final bill will be displayed and saved in "invoice.txt".

Algorithm

1. Start the program.
2. Display the store heading.
3. Enter the customer name and number of items.
4. Initialize the total amount to zero.
5. Repeat the following steps for each item:
   - Enter item name, quantity and price.
   - Calculate item amount (Quantity × Price).
   - Add the item amount to the total.
6. Enter discount percentage and GST percentage.
7. Calculate the discount amount.
8. Calculate the subtotal after discount.
9. Calculate GST on the subtotal.
10. Calculate the final bill amount.
11. Generate the invoice with customer details, date and item information.
12. Save the invoice in the "invoice.txt" file.
13. Display the final bill amount.
14. Stop the program.

Logic Flow

Start → Enter Customer Details → Enter Number of Items → Enter Item Details → Calculate Item Amount → Calculate Total → Enter Discount and GST → Calculate Final Bill → Generate Invoice → Save Invoice in Text File → Display Final Bill → Stop.

Project Directory Structure

Retail-Shopping-Invoice-Generator/
│
├── main.py
├── invoice.txt
├── README.md
├── LICENSE
└── Invoice_screenshot.png

File Description

File Name| Description
main.py| Main Python source code
invoice.txt| Stores the generated invoice
README.md| Project documentation
LICENSE| Project license
Invoice_screenshot.png| Sample output screenshot

Testing and Validation

Test Case| Input| Expected Result
Test 1| Single item| Invoice generated successfully
Test 2| Multiple items| Total amount calculated correctly
Test 3| Discount and GST| Final bill calculated correctly

Sample Output

![Invoice Output](invoice_screenshot.png)

Individual Contribution

Author: Kuheli Gayen.

Project: Retail Shopping Invoice Generator

Contribution:

- Designed and developed the Python program.
- Implemented item price and quantity calculations.
- Added discount and GST calculations.
- Implemented invoice generation.
- Saved invoice details in a text file.

Limitations

- The project uses a command-line interface.
- Invoice details are stored in a text file.
- It does not use a database.

Future Scope

- Add a graphical user interface (GUI).
- Generate PDF invoices.
- Store customer details in a database.
- Add more billing features.

References and Acknowledgements

- Python Official Documentation
- Visual Studio Code
- Faculty guidance and support

Thank you for using the Retail Shopping Invoice Generator!