# Lottery Project – Create Draw Automation with Validation and Error Handling

## Project Description

This project automates the **Create Draw** functionality of the Lottery Admin Portal using Selenium WebDriver with Python. The automation covers the complete workflow from admin login to draw creation while validating critical datetime fields and implementing error handling mechanisms.

The primary objective of this automation is to verify that all mandatory fields accept valid input values and to identify any defects during the draw creation process. Special focus was given to validating the Draw Date, Draw Start Date, and Draw End Date fields, where unexpected behavior was observed.


## What I Have Done

* Automated Admin Login using valid credentials.
* Navigated to the Draw Management module.
* Validated successful navigation to the Draws page.
* Opened the Create Draw form.
* Entered all mandatory draw details.
* Selected Draw Status from the dropdown.
* Entered Draw Description.
* Implemented validation for:

  * Draw Date
  * Draw Start Date
  * Draw End Date
* Retrieved actual field values using Selenium.
* Compared actual values against expected values.
* Implemented logging for failed validations.
* Captured screenshots when validation failures occurred.
* Submitted the Create Draw form.


## Modules Covered

### 1. Admin Login Module

* Admin Authentication Validation
* Dashboard Access Validation

### 2. Draw Management Module

* Draw Navigation Validation
* Create Draw Form Validation

### 3. Draw Creation Module

* Draw Details Entry
* Dropdown Handling
* Description Entry
* Form Submission

### 4. Error Handling Module

* Datetime Field Validation
* Logging Implementation
* Screenshot Capture
* Failure Analysis


## Technologies Used

* Python
* Selenium WebDriver
* Chrome Browser
* ChromeDriver
* XPath Locators
* CSS Selectors
* Name Locators
* Explicit Waits (WebDriverWait)
* Expected Conditions (EC)
* Python Logging Module


## Test Scenarios Covered

### Admin Login Validation

* Verify successful login using valid admin credentials.

### Draw Navigation Validation

* Verify navigation to Draws page.

### Create Draw Validation

* Verify Create Draw page opens successfully.
* Verify all mandatory fields accept input values.
* Verify Status dropdown selection.
* Verify Description field entry.

### Draw Date Validation

* Enter datetime value into Draw Date field.
* Retrieve actual stored value.
* Compare actual value with expected value.

### Draw Start Date Validation

* Enter datetime value into Draw Start Date field.
* Retrieve actual stored value.
* Compare actual value with expected value.

### Draw End Date Validation

* Enter datetime value into Draw End Date field.
* Retrieve actual stored value.
* Compare actual value with expected value.


## Error Handling Logic Implemented

### Draw Date Validation

```python
actual_draw_date = draw_date.get_attribute("value")

if actual_draw_date != "2026-06-20T18:00":
    logging.error(
        f"Draw Date Failed. Expected: 2026-06-20T18:00 Actual: {actual_draw_date}"
    )
    driver.save_screenshot("drawdate_error.png")
```

### Draw Start Date Validation

```python
actual_start_date = start_date.get_attribute("value")

if actual_start_date != "2026-06-20T18:00":
    logging.error(
        f"Draw Start Date Failed. Expected: 2026-06-20T18:00 Actual: {actual_start_date}"
    )
    driver.save_screenshot("drawstartdate_error.png")
```

### Draw End Date Validation

```python
actual_end_date = end_date.get_attribute("value")

if actual_end_date != "2026-06-20T18:00":
    logging.error(
        f"Draw End Date Failed. Expected: 2026-06-20T18:00 Actual: {actual_end_date}"
    )
    driver.save_screenshot("drawenddate_error.png")
```


## Validation Results

| Field           | Expected Value   | Actual Value      | Result |
| --------------- | ---------------- | ----------------- | ------ |
| Draw Date       | 2026-06-20T18:00 | 60620-02-20T18:00 | Fail   |
| Draw Start Date | 2026-06-20T18:00 | 60620-02-20T18:00 | Fail   |
| Draw End Date   | 2026-06-20T18:00 | 60620-02-20T18:00 | Fail   |


## Bug Identified

A defect was identified in the datetime fields:
* Draw Date
* Draw Start Date
* Draw End Date

The application does not store the datetime values in the expected format. Instead of:

```text
2026-06-20T18:00
```

the application stores:

```text
60620-02-20T18:00
```

This causes validation failures and indicates an issue with datetime field handling.


## Artifacts Generated

* test.log
* drawdate_error.png
* drawstartdate_error.png
* drawenddate_error.png


## Sample Log Output

```text
ERROR - Draw Date Failed. Expected: 2026-06-20T18:00 Actual: 60620-02-20T18:00

ERROR - Draw Start Date Failed. Expected: 2026-06-20T18:00 Actual: 60620-02-20T18:00

ERROR - Draw End Date Failed. Expected: 2026-06-20T18:00 Actual: 60620-02-20T18:00
```


## Learning Outcomes

* Selenium WebDriver Automation
* Admin Portal Testing
* Form Validation Testing
* Date and Time Field Validation
* Error Handling Techniques
* Logging Implementation
* Screenshot Capture for Failures
* Explicit Waits
* Dropdown Handling using Select Class
* Bug Identification and Reporting
* End-to-End Functional Testing


## Conclusion

Successfully automated the Create Draw workflow and implemented validation checks for critical datetime fields. Logging and screenshot capture mechanisms were added to support debugging and defect analysis. A bug was identified in the Draw Date, Draw Start Date, and Draw End Date fields where the application stores incorrect datetime values, resulting in validation failures.

