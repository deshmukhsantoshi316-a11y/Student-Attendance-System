# STUDENT ATTENDANCE SYSTEM

class Teacher:
    def __init__(self, name, t_id, pwd):
        self.name = name
        self.teacher_id = t_id
        self.password = pwd


# SUBJECT CLASS----------------

class Subject:

    def __init__(self, name, teacher_name, t_id, pwd, system):
        self.name = name
        self.teacher = Teacher(teacher_name, t_id, pwd)
        self.system = system

    # ---------------- LOGIN ----------------
    def login_teacher(self):
        print(f"\n--- LOGIN ({self.name}) ---")

        t_id = input("Teacher ID: ")
        pwd = input("Password: ")

        if t_id == self.teacher.teacher_id and pwd == self.teacher.password:
            print(f"✔ Welcome {self.teacher.name}")
            return True

        print(" Wrong ID or Password")
        return False

    # ---------------- CLASS SELECT ----------------
    def select_class_batch(self):

        cls = input("\nSelect Class (1 = 11th, 2 = 12th): ")
        batch = input("Select Batch (A/B): ").upper()

        key = (cls, batch)

        # INIT ATTENDANCE STRUCTURE
        if key not in self.system.attendance:
            self.system.attendance[key] = {}

            for subj in self.system.subjects.keys():
                self.system.attendance[key][subj] = {}

                for student in self.system.student_groups[key]:
                    self.system.attendance[key][subj][student] = []

        return key

    # ---------------- MARK ATTENDANCE ----------------
    def mark_attendance(self, key):

        print("\n--- MARK ATTENDANCE ---")

        for student in self.system.student_groups[key]:

            print(f"\nStudent: {student}")

            for subject in self.system.subjects.keys():

                status = input(f"{subject} (P/A): ").upper()

                if status not in ["P", "A"]:
                    status = "A"

                self.system.attendance[key][subject][student].append(status)

        print("\n✔ Attendance Saved Successfully")

    # ---------------- VIEW SUBJECT ----------------
    def view_all_attendance(self, key):

        print(f"\n--- {self.name} Attendance Report ---")

        data = self.system.attendance[key][self.name]

        for student, rec in data.items():

            percent = (rec.count("P") / len(rec) * 100) if rec else 0
            status = "PASS" if percent >= 50 else "FAIL"

            print(f"{student}: {rec} | {percent:.2f}% | {status}")

    # ---------------- STUDENT REPORT ----------------
    def student_report(self, key):

        data = self.system.attendance[key]

        students = list(data[list(data.keys())[0]].keys())

        print("\nStudents:", students)

        name = input("Enter student name: ")

        if name not in students:
            print(" Student not found")
            return

        print(f"\n--- Report for {name} ---")

        total = 0
        passed = 0

        for subject, students_data in data.items():

            rec = students_data[name]
            percent = (rec.count("P") / len(rec) * 100) if rec else 0

            result = "PASS" if percent >= 50 else "FAIL"

            total += 1
            if result == "PASS":
                passed += 1

            print(f"{subject}: {rec} | {percent:.1f}% | {result}")

        overall = (passed / total) * 100

        print("\nOVERALL:", f"{overall:.1f}%")
        print("FINAL RESULT:", "PASS" if overall >= 50 else "FAIL")

    # ---------------- MENU ----------------
    def menu(self, key):

        while True:

            print(f"\n--- MENU ({self.name}) ---")
            print("1. Mark Attendance")
            print("2. View Subject Report")
            print("3. Student Report")
            print("4. Exit")

            ch = input("Choice: ")

            if ch == "1":
                self.mark_attendance(key)

            elif ch == "2":
                self.view_all_attendance(key)

            elif ch == "3":
                self.student_report(key)

            elif ch == "4":
                break

            else:
                print(" Invalid Choice")


# MAIN SYSTEM------------------

class AttendanceSystem:

    def __init__(self):

        self.student_groups = {
            ("1", "A"): ["Payal","Saniya","Priya","Vishu","Aniket"],
            ("1", "B"): ["Rasika","Sakshi","Sai","Avinash","Sanika"],
            ("2", "A"): ["Raavi","Sandeep","Kshitij","Kunal","Sanket"],
            ("2", "B"): ["Mansi","Abhi","Krisha","Reshma","Abhay"]
        }

        self.attendance = {}

        self.subjects = {}

        self.subject_objs = {
            1: Subject("Accountancy","Priya-Mam","acc123","acc@123",self),
            2: Subject("Business Studies","Saniya-Mam","bst123","bst@123",self),
            3: Subject("Economics","Payal-Mam","eco123","eco@123",self),
            4: Subject("Mathematics","Sakshi-Mam","math123","math@123",self)
        }

        for s in self.subject_objs.values():
            self.subjects[s.name] = s

    # ---------------- START SYSTEM ----------------
    def start(self):

        while True:

            print("\n--- SUBJECT LIST ---")

            for i, s in self.subject_objs.items():
                print(f"{i}. {s.name}")

            try:
                choice = int(input("Enter Subject No: "))
                sub = self.subject_objs.get(choice)
            except:
                print(" Invalid Input")
                continue

            if sub and sub.login_teacher():
                key = sub.select_class_batch()
                sub.menu(key)


AttendanceSystem().start()