This document provides a clear overview of the test automation project, including prerequisites and instructions for setup and execution.

Orange HRM Login Automation Tests
This project contains automated test scripts written in Python using the Selenium framework to test the login functionality of the Orange HRM web application. The test cases are based on the manual test scenarios provided in the assignment.

Prerequisites
To run these test scripts, you need to have the following installed on your system:

Python 3.x

pip (Python's package installer)

Google Chrome (The scripts are configured to use ChromeDriver)

Setup and Installation
Clone or download this project to your local machine.

Navigate to the project directory in your terminal.

Install the required Python libraries using the requirements.txt file:

Bash

pip install -r requirements.txt
Project Structure
The project consists of individual test files, each corresponding to a specific test case from the provided Excel sheet. The file names follow a standard test_ prefix for discovery by the unittest framework.

test_tc001_valid_login.py

test_tc002_invalid_password.py

test_tc003_invalid_username.py

test_tc004_blank_username.py

test_tc005_blank_password.py

test_tc006_both_fields_blank.py

test_tc007_login_with_enter.py

test_tc008_case_insensitive.py

How to Run the Tests
You can run the tests in two ways:

1. Run an individual test file:
To run a specific test case, execute the file from your terminal:

Bash

python -m unittest <filename>
Example:
python -m unittest test_tc001_valid_login.py

2. Run all tests in the project:
The unittest framework can automatically discover and run all test files in the directory.

Bash

python -m unittest discover
This command will find all files named test_*.py and run the tests contained within them, providing a summary of the results.