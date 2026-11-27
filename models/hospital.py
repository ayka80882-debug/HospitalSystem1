from models.appointment import Appointment

class Hospital:
    def __init__(self, name):
        self.name = name
        self.doctors = []
        self.patients = []
        self.appointments = []

    def _findDoctorByID(self, doctorID):
        for doctor in self.doctors:
            if doctor.doctorID == doctorID:
                return doctor
        return 
    
    def _findPatientByID(self, patientID):
        for patient in self.patients:
            if patient.patientID == patientID:
                return patient
        return 

    def addDoctor(self, doctor):
        self.doctors.append(doctor)
        print("Doctor added successfully.")

    def addPatient(self, patient):
        self.patients.append(patient)
        print("Patient added successfully.")

    def showDoctors(self):
        if not self.doctors:
            print("No doctors found.")
            return

        for doctor in self.doctors:
            doctor.showInfo()
            print("-" * 20)

    def showPatients(self):
        if not self.patients:
            print("No patients found.")
            return
        
        for patient in self.patients:
            patient.showInfo()
            print("-" * 20)

    def createAppointment(self, doctorID, patientID, date, time):
        doctor = self._findDoctorByID(self, doctorID)
        patient = self._findPatientByID(self, patientID)

        if doctor is None or patient is None:
            print("Doctor or patient not found.")
            return

        appointmentID = len(self.appointments) + 1
        appointment = Appointment(appointmentID, doctor, patient, date, time)
        self.appointments.append(appointment)
        print("Appointment created.")

    def showAppointments(self):
        if not self.appointments:
            print("No appointments found.")
        for appointment in self.appointments:
            appointment.showInfo()
           