from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse
from pathlib import Path
import json
import uuid
import hash

HOST = "localhost"
PORT = 8080
LEASE_TIME = 1800

# Fetch all the users
def get_all_users():
    db = Path("storage")
    file_path = db / f"users.txt"
    users = []
    with open(file_path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:  # ← make sure this check exists
                record = json.loads(line)
                users.append(record)
    return users

# Write all users after modification back to the file
def write_all_users(users):
    db = Path("storage")
    file_path = db / f"users.txt"
    with open(file_path, "w", encoding="utf-8") as fw:
        for u in users:
            fw.write(json.dumps(u) + "\n")

# Create a user helper function
def add_user(username , password):
    users = get_all_users()
    data = {"id": str(uuid.uuid4()), "username": username, "password": hash.hash_password(password), "session-id": "", "expiry": 0}
    flag = True
    for user in users:
        if user["username"] == username:
                flag = False
                break
    if flag:    
        users.append(data)
        write_all_users(users)
        db = Path("storage")
        file_path = db / f"{data['id']}.txt"
        file_path.touch()
    return flag

# Authentication helper
def auth_user(username, password, timestamp):
    users = get_all_users()

    for user in users:
        if user["username"] == username and hash.verify_password(user["password"], password):
            user["session-id"] = str(uuid.uuid4())
            user["expiry"] = timestamp + LEASE_TIME
            print(user)
            write_all_users(users)
            return {"session-id": user["session-id"]}
    return False
            
# Middleware
def authoriseUser(username, session_id, timestamp):
    users = get_all_users()
    for user in users:
        if user["username"] == username and user["session-id"] == session_id:
                if user["expiry"] > timestamp:
                    return {"id": user["id"]}
                else:
                    user["session-id"] = ""
                    user["expiry"] = 0
                    write_all_users(users)
                    return False
    return False
    
# Fetch all the tasks
def read_tasks(file_path):
    tasks = []
    with open(file_path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                tasks.append(json.loads(line))
    return tasks

# Write to the user.id.txt file
def write_tasks(file_path, tasks):
    with open(file_path, "w", encoding="utf-8") as f:
        for task in tasks:
            f.write(json.dumps(task) + "\n")



class routeHandler(BaseHTTPRequestHandler):

# REQ/RES Helper methods
    def send_html(self, html, status=200):
        # html.encode method converts the string to bytes using utf-8 encoding
        body = html.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "text/html")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()

        # This is the method provide by the class BaseHTTPRequestHandler to send response body but it only accepts bytes, so we read the file in binary mode and send it directly
        self.wfile.write(body)

    def send_json(self, data, status=200):
        # json.dumps method converts a Python object into a JSON string.
        body = json.dumps(data).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)



# Get Routes
    def do_GET(self):
        static_pages = {
            "/": "index.html",
            "/register": "register.html",
            "/task": "task.html",
        }
        
        # self.path gives the full path(route after the host name) including query parameters
        route = self.path.split("?")[0]  
        if route in static_pages:
            filename = static_pages[route]
            with open(filename, "rb") as f:
                content = f.read()
            self.send_response(200)
            self.send_header("Content-Type", "text/html")
            self.end_headers()
            self.wfile.write(content)
            return
            

        # The urlparse method takes a complete URL string and breaks it down into its individual component pieces such as scheme, netloc, path, params, query, and fragment. It returns a ParseResult object that contains these components as attributes.
        parsed = urlparse(self.path)
        
        # Used to retrieve the specificc comoponent in from the parsed object
        params = parse_qs(parsed.query)

        if route == "/getAllTask":
            username = params.get("username", [""])[0]
            session_id = params.get("session-id", [""])[0]
            timestamp = int(params.get("timestamp", [0])[0])
            flag = authoriseUser(username, session_id, timestamp)

            if flag == False:
                self.send_json({"error": "Session expired"}, 401)
                return
            else:
                db = Path("storage")
                file_path = db / f"{flag['id']}.txt"
                tasks = read_tasks(file_path)
            # print(tasks)
            self.send_json(tasks)

# Post Routes
    def do_POST(self):
        content_length = int(self.headers.get("Content-Length", 0))
        raw_data = self.rfile.read(content_length)
        try:
            # parses a JSON-formatted string and converts it into a corresponding Python object
            data = json.loads(raw_data.decode("utf-8"))
        except json.JSONDecodeError:
            self.send_json({"error": "Invalid JSON"}, 400)
            return

# Register User 
        if self.path == "/create-user":
            username = data.get("username", "")
            password = data.get("password", "")

            if add_user(username, password):
                self.send_json({
                    "username": username
                })
            else:
                self.send_json({"error": "User Already Exists, Click here to login",
                }, 400)
      
# Login User
        if self.path == "/login-user":
            username = data.get("username", "")
            password = data.get("password", "")
            timestamp = data.get("timestamp", 0)
            user_data = auth_user(username, password, timestamp)

            if user_data == False:
                self.send_json({"error": "Invalid credentials or User not found"}, 400)
            else:
                self.send_json({
                    "username": username,
                    "session-id": user_data["session-id"],
                    "url": "http://localhost:8080/task"
                })
            return

# Add Task
        if self.path == "/add-task":
            username = data.get("username", "")
            timestamp = data.get("timestamp", 0)
            session_id = data.get("session_id", "")
            text = data.get("text", "").strip()

            flag = authoriseUser(username, session_id, timestamp)
            if flag == False:
                self.send_json({"error": "Session expired"}, 401)
                return
            else:
                db = Path("storage")
                file_path = db / f"{flag['id']}.txt"
                
                if not file_path.is_file():
                    self.send_json({"error": "User not found or Deleted"}, 404)
                    return

                if not text:
                    self.send_json({"error": "Task text is empty"}, 400)
                    return

                record = {"id": str(uuid.uuid4()), "message": text, "marked": 0}
                with open(file_path, "a", encoding="utf-8") as f:
                    f.write(json.dumps(record) + "\n")

                self.send_json(record)
            return

# Delete Task
        if self.path == "/delete-task":
            username = data.get("username", "")
            session_id = data.get("session_id", "")
            timestamp = data.get("timestamp", 0)
            task_id = data.get("id", "")
            flag = authoriseUser(username, session_id, timestamp)
            if flag == False:
                self.send_json({"error": "Session expired"}, 401)
                return
            else:
                db = Path("storage")
                file_path = db / f"{flag['id']}.txt"
                if not file_path.is_file():
                    self.send_json({"error": "User not found"}, 404)
                    return

                tasks = read_tasks(file_path)
                flag = True
                remainingTasks = []
                for task in tasks:
                    if task["id"] == task_id:
                        flag = False
                    else:
                        remainingTasks.append(task)

                if flag:
                    self.send_json({"error": "Task not found"}, 404)
                    return

                write_tasks(file_path, remainingTasks)
                self.send_json({"success": True})
            return

# Mark Task
        if self.path == "/mark-task":
            username = data.get("username", "")
            session_id = data.get("session_id", "")
            timestamp = data.get("timestamp", 0)
            task_id = data.get("id", "")
            flag = authoriseUser(username, session_id, timestamp)
            if flag == False:
                self.send_json({"error": "Session expired"}, 401)
                return
            else:
                db = Path("storage")
                file_path = db / f"{flag['id']}.txt"
                tasks = read_tasks(file_path)
                found = False
                for task in tasks:
                    if task["id"] == task_id:
                        if task["marked"] == 0:
                            task["marked"] = 1
                        else:
                            task["marked"] = 0
                        found = True
                        break

                if not found:
                    self.send_json({"error": "Task not found"}, 404)
                    return

                write_tasks(file_path, tasks)
                self.send_json({"success": True})
            return

# Logout
        if self.path == "/logout":
            username = data.get("username", "")
            users = get_all_users()

            for user in users:
                if user["username"] == username:
                    user["session-id"] = ""
                    user["expiry"] = 0
                    write_all_users(users)
                    self.send_json({"success": True})
                    return

            self.send_json({"error": "Error Logining Out"}, 400)
            return

        
# Server
if __name__ == "__main__":
    server = HTTPServer((HOST, PORT), routeHandler)
    print(f"Server running at http://{HOST}:{PORT}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        server.server_close()