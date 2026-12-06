# Employee Record System
A simple employee record system with the following instructions.

You have been tasked with creating an Employee Record System for your company's Human
Resources (HR) department.
The system will be used to enter and manage employee information, including employees' full names, departments, and employment statuses.
Users must be able to add employees, edit existing employee records, and view employee information through a graphical user interface (GUI).
Your application must meet the following requirements.

Project Requirements
1. Creating Text with Label Widgets
Use Tkinter Label widgets to identify the following fields:
• Employee Name
• Department
• Employment Status
Include an appropriate application title and a label identifying the employee record display area.

2. Adding Borders and Padding
• Add borders to labels using appropriate border styles and widths.
• Apply internal and external padding to organize the interface and prevent widgets from appearing crowded.
• Arrange the widgets to create a clear, readable, and user-friendly interface.
Hint: Consider using relief, borderwidth, padx, pady, ipadx, and ipady.

3. Adding Entry Widgets
Include an Entry widget for entering an employee's full name.
The application must retrieve the name entered by the user when adding or editing an employee record.

4. Adding a Department Drop-down List
Use a Tkinter OptionMenu widget to allow users to select an employee's department from the following
options:
• Human Resources
• Finance
• Information Technology
• Marketing
• Operations
Only one department may be selected at a time.

5. Adding Checkbutton Widgets
Include a Checkbutton widget to indicate whether an employee is full-time or part-time.
• Checked: Full-Time
• Unchecked: Part-Time
The application must correctly identify and store the employee's employment status.

6. Adding Button Widgets
Your application must include the following buttons:
Add Employee
• Retrieves employee information from the input fields.
• Validates the information before adding the employee.
• Adds the employee to the employee record system.
• Updates the employee record display to show the newly added employee.
• Clears the input fields after successfully adding the employee.
Edit Employee
• Allows the user to select an existing employee from the Listbox.
• Displays the selected employee's information in the input fields.
• Allows the user to modify the employee's name, department, or employment status.
• Updates the existing employee record rather than creating a duplicate.
• Refreshes the Listbox to display the updated information.
• Clears the input fields after successfully updating the employee.
Quit
• Closes the application when clicked.

7. Adding a Listbox Widget
Use a Listbox widget to display employee records.
• Each record must display the employee's name, department, and employment status.
• The Listbox must update after adding or editing an employee.
• Users must be able to select an existing employee record for editing.
• Selecting a record must display the corresponding employee information in the input fields.
Hint: Consider using .curselection() to identify the selected employee and .get() to retrieve a selected
Listbox item.

8. Adding a Scrollbar
• Attach a vertical Scrollbar to the Listbox.
• Ensure the Scrollbar works when the number of employee records exceeds the visible Listbox area.
• The Scrollbar must be connected to the Listbox so users can navigate through the records.

9. Input Validation and Error Handling. You can use if/elif/else when needed.
The program must display an appropriate message and prevent an invalid operation when the employee's name is empty, no department is selected, or the user attempts to edit without selecting an employee.

10. Functions and Code Organization
Your program must use separate functions to perform the major operations. For instance, your application use functions to:
• Add an employee.
• Edit an employee.
• Display employee records.
• Validate input.
• Clear input fields.
• Close the application.

Required GUI Layout (output)
Organize the application from top to bottom as follows:
1. Application title
2. Employee Name label and Entry widget
3. Department label and drop-down list
4. Employment Status
5. Add Employee and Edit Employee buttons
6. Employee Record Display
7. Quit button
