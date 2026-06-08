# Lottery Project – New Game Creation Automation

## Project Description

This project automates the **Create Draw** functionality of the Lottery Web Application Admin Portal using Selenium WebDriver with Python.

The automation validates the end-to-end workflow of creating a lottery draw by logging in as an administrator, navigating to the Draw Management module, entering draw details, selecting draw status, providing descriptions, and submitting the draw creation form.

The objective of this automation is to verify that the Draw Creation process functions correctly and accepts valid input data for all mandatory fields.


## What I Have Done

* Automated Admin Login functionality using valid credentials.
* Automated navigation to the Draw Management module.
* Validated successful redirection to the Draws page.
* Automated opening of the Create Draw form.
* Entered draw details including:

  * Game Type ID
  * Draw Name
  * Prize Pool
  * Ticket Price
  * Maximum Entries
  * Minimum Entries
  * Draw Date
  * Draw Start Date
  * Draw End Date
  * RNG Seed Hash
* Automated Status dropdown selection.
* Automated Description field entry.
* Submitted the Create Draw form.
* Performed end-to-end validation of the draw creation workflow.


## Modules Covered

### 1. Admin Login Module

* Admin Authentication Validation
* Successful Login Verification

### 2. Draw Management Module

* Draws Page Navigation
* Create Draw Form Validation
* Draw Creation Workflow

### 3. Form Validation Module

* Text Field Entry Validation
* Number Field Validation
* Date Field Entry Validation
* Dropdown Selection Validation
* Description Field Validation


## Technologies Used

* Python
* Selenium WebDriver
* Chrome Browser
* ChromeDriver
* XPath Locators
* CSS Selectors
* Name Locators
* Explicit Waits
* Expected Conditions (EC)


## Test Scenarios Covered

### Admin Login Validation

* Verify successful login using valid admin credentials.
* Verify LottoAdmin dashboard visibility after login.

### Draw Navigation Validation

* Verify navigation to the Draws page.
* Verify Create Draw page accessibility.

### Draw Creation Validation

* Verify successful entry of Game Type ID.
* Verify successful entry of Draw Name.
* Verify successful entry of Prize Pool.
* Verify successful entry of Ticket Price.
* Verify successful entry of Maximum Entries.
* Verify successful entry of Minimum Entries.
* Verify successful entry of Draw Date.
* Verify successful entry of Draw Start Date.
* Verify successful entry of Draw End Date.
* Verify successful entry of RNG Seed Hash.
* Verify Status dropdown selection.
* Verify Description field entry.
* Verify Create Draw button functionality.


## Validations Implemented

* URL Validation
* Element Visibility Validation
* Form Entry Validation
* Dropdown Validation
* Navigation Validation
* Functional Validation


## Automation Flow

1. Launch Admin Portal.
2. Login using valid admin credentials.
3. Navigate to Draws module.
4. Open Create Draw form.
5. Enter draw details.
6. Select draw status from dropdown.
7. Enter draw description.
8. Submit Create Draw form.
9. Close browser session.


## Automation Highlights

* Automated complete Create Draw workflow.
* Automated form filling for multiple input types.
* Handled dropdown selection using Selenium Select class.
* Implemented synchronization using Explicit Waits.
* Validated successful page navigation.
* Performed end-to-end testing of Draw Management functionality.
* Used dynamic element handling for Description field input.


## Learning Outcomes

* Selenium WebDriver Automation
* Admin Portal Testing
* Form Automation Testing
* Dropdown Handling using Select Class
* Explicit Wait Implementation
* XPath and CSS Selector Strategies
* End-to-End Functional Testing
* Dynamic Web Element Handling
* Navigation Validation