# Simple Task Tracker

A lightweight, user-wise task management web application built entirely using native Python (no external frameworks or libraries) for the backend and HTML/JS for the user interface. 

## Technology Used
- **Backend:** Native Python (`BaseHTTPRequestHandler` library) to serve the app, handle JSON APIs, manage sessions, and handle file system interactions.
- **Frontend:** HTML and JavaScript for a responsive, clean web user interface.
- **Database:** Local file system storage (Text/File-based DB). 

## Features Completed

### User Management & Security
- **User Authentication:** Registration and Login functionality.
- **Password Security:** Passwords are securely hashed using **SHA256** instead of being stored in plain text.
- **Session Management:** Uses stateless session tokens with expiry validation to keep users logged in securely.
### Task Management (User-Wise)
- Add new tasks.
- View personal task lists.
- Mark tasks as completed.
- Delete tasks.

## Project File Structure

```text
├── storage/            # Local directory where text-based database files are stored
├── hash.py             # Script handling SHA256 password hashing
├── index.html          # Login / Landing interface
├── register.html       # User registration interface
├── task.html           # Main task tracker dashboard interface
├── main.py             # Native Python server script and API router
└── Readme.md           
```

## How to Run
- git clone
- cd simple-task-manager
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

#### Reviewer Feedback:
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

#### Reviewer Feedback:
Nice work..









