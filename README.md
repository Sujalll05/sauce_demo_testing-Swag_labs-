SauceDemo Testing Project
Project Overview
This project demonstrates Manual Testing and Automation Testing of the SauceDemo web application (https://www.saucedemo.com), a sample e-commerce platform used for QA practice.
The project covers end-to-end testing of critical functionalities including user authentication, product selection, cart management, and checkout processes. It includes a comprehensive Test Plan, Test Cases, Bug Reports, and Selenium automation scripts developed using Python and PyTest.

Objectives
•	Validate core application functionality.
•	Identify and document defects.
•	Automate critical user workflows.
•	Generate test execution reports.
•	Demonstrate QA and Test Automation skills.

Testing Scope
Manual Testing
•	Login Functionality
•	Product Inventory Validation
•	Add to Cart
•	Cart Management
•	Checkout Process
•	Negative Testing
•	Exploratory Testing
Automation Testing
•	Valid User Login
•	Add Product to Cart
•	Complete Checkout Process
•	Login Validation for Different User Types









Project Structure
Saucedemo_testing
│
├── POM
│   ├── login.py
│   └── cart_checkout.py
│
├── TestScripts
│   ├── test_login_std.py
│   └── test_case02.py
│
├── Defects
│   ├── Bug_Report.xlsx
│   └── TestExecutionReport.html
│
├── TestCases
│   └── Test_Cases.xlsx
│
├── TestPlan
│   └── Test_Plan.pdf
│
├── conftest.py
├── pytest.ini
├── requirements.txt
└── README.md

Tools & Technologies
•	Python
•	Selenium WebDriver
•	PyTest
•	PyTest HTML Reports
•	Page Object Model (POM)
•	Chrome Browser
•	Git & GitHub


Test Data
Username	Password
standard_user	secret_sauce
locked_out_user	secret_sauce
problem_user	secret_sauce
performance_glitch_user	secret_sauce

Running Tests
Execute all test cases:
pytest -vs
Generate HTML Report:
pytest -vs --html=Defects/TestExecutionReport.html --self-contained-html

Test Deliverables
•	Test Plan
•	Test Cases
•	Bug Reports
•	Selenium Automation Scripts
•	HTML Execution Report

Key Learning Outcomes
•	Manual Testing Techniques
•	Defect Reporting
•	Selenium Automation
•	PyTest Framework
•	Page Object Model Design Pattern
•	Test Reporting
•	GitHub Project Management

Author
Sujal Virdande
QA Automation Testing Project – SauceDemo
