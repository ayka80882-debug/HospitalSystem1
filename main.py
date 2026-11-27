from models.doctor import Doctor
from models.patient import Patient
from models.hospital import Hospital


hospital = Hospital("City Hospital")


doctor1 = Doctor("Aysel", "Aliyeva",40,"0507898980", 1, "Cardiology", 10)
patient1 = Patient("Ali", "Mammadov",29, "0559876543", 101, "A+")


hospital.addDoctor(doctor1)
hospital.addPatient(patient1)


print("------Doctor Information------")
hospital.showDoctors()


print("------Patient Information------")
hospital.showPatients()


print("------Creating Appointment------")
hospital.createAppointment(1, 101, "2026-12-01","14:30")
hospital.showAppointments()


print("------Medical History------")
print(patient1.getMedicalHistory())