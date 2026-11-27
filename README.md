# 🏥 Hospital System

A simple hospital management system built in Python to practice *Object-Oriented Programming*. Add doctors and patients, view their info, and schedule appointments, all from the console. 🩺

---

## ✨ Features

- 👩‍⚕️ Add and list doctors
- 🧑‍🤝‍🧑 Add and list patients
- 📅 Create appointments by doctor ID and patient ID (status: Scheduled)
- 📋 View all appointments
- 📁 Read and update a patient's private medical history

---

## 🗂️ Project Structure


HospitalSystem/
├── main.py
└── models/
    ├── __init__.py
    ├── person.py
    ├── doctor.py
    ├── patient.py
    ├── appointment.py
    └── hospital.py


---

## 🧱 Classes

| Class | What it does |
|---|---|
| 👤 Person | Base class: name, surname, age, phone |
| 👩‍⚕️ Doctor | Inherits Person, adds doctor ID, specialization, experience |
| 🧑‍🦱 Patient | Inherits Person, adds patient ID, blood group, medical history |
| 📅 Appointment | Links a doctor and a patient with a date, time and status |
| 🏥 Hospital | Manages doctors, patients and appointments |

---

## 🎯 OOP Concepts Used

- 🧬 *Inheritance:* Doctor and Patient inherit from Person
- 🔒 *Encapsulation:*
  - patientID → public
  - _bloodGroup → protected
  - __medicalHistory → private, accessed only via getMedicalHistory() and updateMedicalHistory()
- 🎭 *Polymorphism:* showInfo() is overridden in each subclass
- 🧩 *Composition:* Appointment holds Doctor and Patient objects, and Hospital holds everything together

---

## 🚀 How to Run

Make sure Python 3 is installed, then:

bash
git clone <your-repo-url>
cd HospitalSystem
python main.py


---

## 🖥️ Example Output

main.py adds one doctor (Aysel Aliyeva, Cardiology, 10 years) and one patient (Ali Mammadov, blood group A+), then creates an appointment for 2026-12-01 at 14:30.


Doctor added successfully.
Patient added successfully.
------Doctor Information------
Doctor ID: 1
Name: Aysel
Surname: Aliyeva
Age: 40
Phone: 0507898980
Specialization: Cardiology
Experience: 10 years
--------------------
------Patient Information------
Patient ID: 101
Name: Ali
Surname: Mammadov
Age: 29
Phone: 0559876543
Blood Group: A+
--------------------
------Creating Appointment------
Appointment created.
Appointment ID: 1
Doctor: Aysel Aliyeva
Patient: Ali Mammadov
Date: 2026-12-01
Time: 14:30
Status: Scheduled
--------------------


---

## 🔮 Possible Improvements

- ✅ Change appointment status to Completed or Cancelled
- 💾 Save data to a file or database
- 🖱️ Add a menu so the user can enter data from the console

---

## 🛠️ Built With

- 🐍 Python 3
