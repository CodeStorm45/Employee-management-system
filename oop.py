
import json
from datetime import datetime

print("Employee Security Management System")

# ==========================================
# PERMISSIONS
# ==========================================

permissions = {
    "Employee": [
        "view_profile",
        "update_profile",
        "view_salary"
    ],

    "Admin": [
        "view_salary",
        "view_employees",
        "manage_employees",
        "assign_roles",
        "delete_users"
    ],

    "Security Analyst": [
        "view_security_logs",
        "manage_security"
    ]
}

ALL_PERMISSIONS = list(dict.fromkeys(
    p for role in permissions.values() for p in role
))


# ==========================================
# SECURITY CLASS
# ==========================================

class Security:

    # Step 1: Record security events

    def log_event(self, actor, action, target, status, details):

        log_data = {
            "timestamp": datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            ),
            "actor": actor,
            "action": action,
            "target": target,
            "status": status,
            "details": details
        }

        with open("security_logs.jsonl", "a") as file:
            file.write(json.dumps(log_data) + "\n")

    # Step 2: Check access permissions

    def check_access(self, employee, required_permission):

        if required_permission in employee.permissions:

            self.log_event(
                employee.emp_id,
                "Access Attempt",
                required_permission,
                "Authorized",
                "Access granted"
            )

            print("Access granted!")
            return True

        else:

            self.log_event(
                employee.emp_id,
                "Unauthorized Access",
                required_permission,
                "Denied",
                "Restricted operation attempted"
            )

            print("Unauthorized access detected!")
            print("Access denied!")

            return False

    # Step 3: Display security logs

    def view_logs(self):

        try:
            with open("security_logs.jsonl", "r") as file:

                print("\n--- SECURITY AUDIT LOGS ---")

                for line in file:

                    log = json.loads(line)

                    print("\nTimestamp:", log["timestamp"])
                    print("Actor:", log["actor"])
                    print("Action:", log["action"])
                    print("Target:", log["target"])
                    print("Status:", log["status"])
                    print("Details:", log["details"])
                    print("-" * 40)

        except FileNotFoundError:
            print("No security logs available!")

    # Step 4: Detect suspicious users

    def detect_unauthorized_users(self):

        attempt_count = {}

        try:
            with open("security_logs.jsonl", "r") as file:

                for line in file:

                    log = json.loads(line)

                    if log.get("action") == "Unauthorized Access":

                        user = log["actor"]

                        attempt_count[user] = (
                            attempt_count.get(user, 0) + 1
                        )

        except FileNotFoundError:
            print("No security logs available!")
            return

        print("\n--- SUSPICIOUS USER REPORT ---")

        suspicious_found = False

        for user, count in attempt_count.items():

            if count >= 3:

                suspicious_found = True

                print("\nUser:", user)
                print("Unauthorized attempts:", count)
                print("Status: Flagged for investigation")

        if not suspicious_found:
            print("No suspicious users detected!")


security = Security()


# ==========================================
# EMPLOYEE CLASS
# ==========================================

class Employee:

    def __init__(self):

        self.name = ""
        self.emp_id = ""
        self.permissions = []

    # Step 1: Employee registration

    def register_employee(self):

        employees = self.load_employees()

        self.name = input("Enter your name: ").strip()
        self.emp_id = input("Enter your employee ID: ").strip()

        if not self.name or not self.emp_id:
            print("Name and employee ID cannot be empty!")
            return

        if self.emp_id in employees:
            print("Employee ID already exists!")
            return

        self.permissions = permissions["Employee"].copy()

        employees[self.emp_id] = {
            "name": self.name,
            "permissions": self.permissions
        }

        self.save_employees(employees)

        print("Employee registered successfully!")

        security.log_event(
            self.emp_id,
            "Employee Registration",
            self.emp_id,
            "Success",
            "Employee registered"
        )

    # Step 2: Load employee records

    def load_employees(self):

        try:
            with open("employees.json", "r") as file:
                return json.load(file)

        except FileNotFoundError:
            return {}

        except json.JSONDecodeError:
            print("Employee file is invalid!")
            return {}

    # Step 3: Save employee records

    def save_employees(self, employees):

        with open("employees.json", "w") as file:
            json.dump(employees, file, indent=4)

    # Step 4: Employee login

    def login(self):

        self.emp_id = input("Enter your employee ID: ").strip()

        employees = self.load_employees()

        if self.emp_id not in employees:

            print("Employee not found!")

            security.log_event(
                self.emp_id or "UNKNOWN",
                "Employee Login",
                "Employee Panel",
                "Failed",
                "Employee ID not found"
            )

            return

        self.name = employees[self.emp_id]["name"]

        self.permissions = permissions["Employee"].copy()

        # Load approved additional permissions

        granted_permissions = self.load_granted_permissions()

        for permission in granted_permissions.get(self.emp_id, []):

            if permission not in self.permissions:
                self.permissions.append(permission)

        print(f"\nWelcome, {self.name}!")

        security.log_event(
            self.emp_id,
            "Employee Login",
            "Employee Panel",
            "Success",
            "Employee logged in"
        )

        self.employee_menu()

    # Step 5: Load granted permissions

    def load_granted_permissions(self):

        try:
            with open("granted_permissions.json", "r") as file:
                return json.load(file)

        except FileNotFoundError:
            return {}

        except json.JSONDecodeError:
            print("Granted permissions file is invalid!")
            return {}

    # Step 6: Employee menu

    def employee_menu(self):

        while True:

            print("\n--- EMPLOYEE PANEL ---")
            print("1. View profile")
            print("2. View permissions")
            print("3. Request permission")
            print("4. Test access")
            print("5. Logout")

            choice = input("Select an option: ").strip()

            if choice == "1":

                if security.check_access(self, "view_profile"):

                    print("Name:", self.name)
                    print("Employee ID:", self.emp_id)

            elif choice == "2":

                print("\nYour permissions:")

                for permission in self.permissions:
                    print("-", permission)

            elif choice == "3":

                self.request_permission()

            elif choice == "4":

                print("\nAvailable operations:")

                for index, permission in enumerate(
                    ALL_PERMISSIONS, start=1
                ):
                    print(f"{index}. {permission}")

                try:
                    option = int(input("Select an operation: "))

                    if 1 <= option <= len(ALL_PERMISSIONS):

                        required_permission = ALL_PERMISSIONS[
                            option - 1
                        ]

                        security.check_access(
                            self,
                            required_permission
                        )

                    else:
                        print("Invalid option!")

                except ValueError:
                    print("Enter a valid number!")

            elif choice == "5":

                security.log_event(
                    self.emp_id,
                    "Employee Logout",
                    "Employee Panel",
                    "Success",
                    "Employee logged out"
                )

                print("Logged out!")
                break

            else:
                print("Invalid option!")

    # Step 7: Request additional permission

    def request_permission(self):

        print("\nAvailable permissions:")

        for permission in ALL_PERMISSIONS:
            print("-", permission)

        permission = input(
            "\nEnter the permission you want: "
        ).strip()

        if permission not in ALL_PERMISSIONS:
            print("Invalid permission!")
            return

        if permission in self.permissions:
            print("You already have this permission!")
            return

        # Load existing requests

        try:
            with open("requests.json", "r") as file:
                requests = json.load(file)

        except FileNotFoundError:
            requests = []

        except json.JSONDecodeError:
            print("Requests file is invalid!")
            return

        # Prevent duplicate pending requests

        for request in requests:

            if (
                request["employee"] == self.emp_id
                and request["permission"] == permission
                and request["status"] == "pending"
            ):

                print("Request already pending!")
                return

        # Create new request

        request = {
            "employee": self.emp_id,
            "permission": permission,
            "status": "pending"
        }

        requests.append(request)

        # Save requests

        with open("requests.json", "w") as file:
            json.dump(requests, file, indent=4)

        # Record request in audit logs

        security.log_event(
            self.emp_id,
            "Permission Request",
            permission,
            "Pending",
            "Employee requested additional permission"
        )

        print("Permission request submitted successfully!")


# ==========================================
# ADMIN CLASS
# ==========================================

class Admin(Employee):

    def admin_menu(self):

        password = input("Enter your admin password: ")

        if password != "admin123":

            security.log_event(
                "UNKNOWN",
                "Admin Login",
                "Admin Panel",
                "Failed",
                "Invalid credentials"
            )

            print("Invalid credentials!")
            return

        print("Admin login successful!")

        security.log_event(
            "ADMIN",
            "Admin Login",
            "Admin Panel",
            "Success",
            "Admin logged in"
        )

        while True:

            print("\n--- ADMIN PANEL ---")
            print("1. Review permission requests")
            print("2. View available permissions")
            print("3. View registered employees")
            print("4. Exit")

            choice = input("Select an operation: ").strip()

            if choice == "1":
                self.review_requests()

            elif choice == "2":
                self.view_permissions()

            elif choice == "3":
                self.view_employees()

            elif choice == "4":

                print("Exiting admin panel!")
                break

            else:
                print("Invalid option!")

    # Step 1: View available permissions

    def view_permissions(self):

        for role, role_permissions in permissions.items():

            print(f"\n{role} Permissions:")

            for permission in role_permissions:
                print("-", permission)

    # Step 2: View employees

    def view_employees(self):

        employees = self.load_employees()

        print("\n--- REGISTERED EMPLOYEES ---")

        if not employees:
            print("No employees registered!")
            return

        for emp_id, data in employees.items():

            print(
                "Employee ID:", emp_id,
                "| Name:", data["name"]
            )

    # Step 3: Review permission requests

    def review_requests(self):

        # Load requests

        try:
            with open("requests.json", "r") as file:
                requests = json.load(file)

        except FileNotFoundError:
            requests = []

        except json.JSONDecodeError:
            print("Requests file is invalid!")
            return

        # Display pending requests

        pending_requests = [
            (index, request)
            for index, request in enumerate(requests)
            if request["status"] == "pending"
        ]

        if not pending_requests:
            print("No pending requests!")
            return

        print("\n--- PENDING REQUESTS ---")

        for index, request in pending_requests:

            print(
                "\nIndex:", index,
                "\nEmployee:", request["employee"],
                "\nPermission:", request["permission"],
                "\nStatus:", request["status"]
            )

        # Admin selects request

        try:
            choice = int(input("\nSelect request index: "))

        except ValueError:
            print("Enter a valid number!")
            return

        # Validate request

        if choice < 0 or choice >= len(requests):
            print("Invalid request!")
            return

        if requests[choice]["status"] != "pending":
            print("Request already reviewed!")
            return

        employee = requests[choice]["employee"]
        permission = requests[choice]["permission"]

        if permission not in ALL_PERMISSIONS:
            print("Invalid permission in request!")
            return

        # Admin decision

        decision = input(
            "Approve or Reject? "
        ).strip().lower()

        if decision == "approve":

            # Load granted permissions

            try:
                with open("granted_permissions.json", "r") as file:
                    granted_permissions = json.load(file)

            except FileNotFoundError:
                granted_permissions = {}

            except json.JSONDecodeError:
                print("Granted permissions file is invalid!")
                return

            # Create employee entry

            granted_permissions.setdefault(employee, [])

            # Add permission

            if permission not in granted_permissions[employee]:
                granted_permissions[employee].append(permission)

            # Save granted permissions

            with open("granted_permissions.json", "w") as file:
                json.dump(granted_permissions, file, indent=4)

            requests[choice]["status"] = "approved"

            print("Permission granted!")

        elif decision == "reject":

            requests[choice]["status"] = "rejected"

            print("Request rejected!")

        else:
            print("Invalid decision!")
            return

        # Record admin approval or rejection

        security.log_event(
            "ADMIN",
            "Permission Review",
            employee,
            requests[choice]["status"],
            f"Permission reviewed: {permission}"
        )

        # Save updated requests

        with open("requests.json", "w") as file:
            json.dump(requests, file, indent=4)


# ==========================================
# SECURITY ANALYST CLASS
# ==========================================

class SecurityAnalyst(Employee):

    def login(self):

        password = input(
            "Enter your security analyst password: "
        )

        if password == "analyst123":

            print("Login successful!")

            security.log_event(
                "SECURITY_ANALYST",
                "Analyst Login",
                "Security Analyst Panel",
                "Success",
                "Analyst logged in"
            )

            self.analyst_menu()

        else:

            print("Invalid credentials!")

            security.log_event(
                "UNKNOWN",
                "Analyst Login",
                "Security Analyst Panel",
                "Failed",
                "Invalid credentials"
            )

    # Security Analyst menu

    def analyst_menu(self):

        while True:

            print("\n--- SECURITY ANALYST PANEL ---")
            print("1. View security logs")
            print("2. Detect unauthorized users")
            print("3. Exit")

            choice = input("Select an operation: ").strip()

            if choice == "1":

                security.view_logs()

            elif choice == "2":

                security.detect_unauthorized_users()

            elif choice == "3":

                print("Exiting analyst panel!")
                break

            else:
                print("Invalid option!")


# ==========================================
# MAIN PROGRAM
# ==========================================

while True:

    choice = input(
        "\n1. Employee registration\n"
        "2. Employee login\n"
        "3. Admin login\n"
        "4. Security Analyst login\n"
        "5. Exit\n"
        "Select an option: "
    ).strip()

    if choice == "1":

        employee = Employee()
        employee.register_employee()

    elif choice == "2":

        employee = Employee()
        employee.login()

    elif choice == "3":

        admin = Admin()
        admin.admin_menu()

    elif choice == "4":

        analyst = SecurityAnalyst()
        analyst.login()

    elif choice == "5":

        print("Exiting Employee Security Management System!")
        break

    else:
        print("Invalid option!")
