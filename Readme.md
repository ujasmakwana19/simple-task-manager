Day 1:
Task: Create a Simple Task Tracker

## Technology Used
HTML JS PYTHON
PYTHON NATIVE to serve and handle apis and store in the file system
HTML JS for web user interface 

## Features Completed
- User Register, login
- User wise
    - Add task
    - View task list
    - Mark task as completed
    - Delete task
Instead of just simple text as password stored in more secured manner as SHA256
Use session tokens to maintain the state less behaviour of logged in user
Handled the server side errors and rendering user-facing messages.


## How to Run
- Extract the zip
- py main.py

## Challenges Faced
- Use the simple file structure to store task.
- To send the json response from the native python server cause it require to be convert into binary for the "BaseHTTPRequestHandler" library


## Improvements Planned
- Good UI
- More validation for the input from the users
- Make the source code more readable and reusable

### DAY1
"Created a Native Python Server
Sync the Task & User to the File (Used .txt file as the DB)
User Register & Login, Add Task,Mark As Read, Delete Task
Reviewer Feedback:
You should return JSON responses with appropriate HTTP status codes instead of HTML from the backend. The frontend should be responsible for handling success/error states and rendering user-facing messages.
You can also improve the application's user experience by making the UI more visually appealing and responsive with additional CSS styling.
This is not currently in scope for the task, but since you have implemented user authentication, consider storing hashed passwords instead of plain-text passwords. Passwords should never be stored in plain text. 
if you are not currently assigned any task, consider replacing the text file storage with a database such as mongodb
 
Overall, good work"

### DAY2
"Features Added:
Instead of just simple text as password , stored password in more secured manner as SHA256
Use session tokens to maintain the state less behaviour of logged in user
Handled the server side errors and rendering user-facing messages
Improved UI

Reviewer Feedback:
"