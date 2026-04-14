![image alt](https://github.com/devallasimhadri/Hospital-Queue-Management/blob/adde902b208fe17e9861358aba19e0941ce204aa/static/images/home.png)

![image alt](https://github.com/devallasimhadri/Hospital-Queue-Management/blob/adde902b208fe17e9861358aba19e0941ce204aa/static/images/departments.png)

![image alt](https://github.com/devallasimhadri/Hospital-Queue-Management/blob/adde902b208fe17e9861358aba19e0941ce204aa/static/images/doctor%20_ashboard.png)

![image alt](https://github.com/devallasimhadri/Hospital-Queue-Management/blob/adde902b208fe17e9861358aba19e0941ce204aa/static/images/doctors%20by%20departments.png)

![image alt](https://github.com/devallasimhadri/Hospital-Queue-Management/blob/adde902b208fe17e9861358aba19e0941ce204aa/static/images/patient_dashoard%20.png)





## 📌 Overview  

The **Hospital Queue Management System** is a complete appointment booking and queue management web application.  
It allows patients to **book doctor appointments**, search by department or doctor, and view their schedules.  
Doctors have their own dashboard, while admins manage **departments, doctors, staff, and appointments**.  

---

## ✨ Features  

### 👨‍⚕️ Patient Side  
- 🔑 User Registration & Login  
- 📅 Book doctor appointments  
- 🔍 Search doctors by **Department** or **Name**  
- 📜 View appointment history & upcoming schedule  

### 🩺 Doctor Side  
- 🔐 Doctor Dashboard (only accessible by Doctor & Admin)  
- 📋 Manage appointments with patients  
- 🧾 View patient queue in real-time  

### 🏢 Admin Side  
- 🏥 Manage Departments  
- 👨‍⚕️ Manage Doctors & Staff  
- 📅 Control Appointments  
- 🔒 Role-based Access (Doctor / Patient / Staff / Admin)  

---

## 📸 Screenshots  

### 🏠 Home Page  
![Home](images/home.png)  

### 🔑 Login Page  
![Login](images/login.png)  

### 🏥 Departments Page  
![Departments](images/departments.png)  

### 👨‍⚕️ Doctors List  
![Doctors](images/doctors.png)  

### 📅 Appointment Booking  
![Booking](images/appointment.png)  

### 👤 Patient Dashboard (My Appointments)  
![Patient Dashboard](static/images/patient_dashboard.png)  

### 👨‍⚕️ Doctor Dashboard  
![Doctor Dashboard](static/images/doctor_dashboard.png)  

### 🛠 Admin Panel  
![Admin Panel](images/admin.png)  

if it is not working then please go static/images folders
---

## 🛠 Tech Stack  
- **Backend:** Django (Python)  
- **Frontend:** HTML, CSS, Bootstrap  
- **Database:** SQLite3 (default, can be changed to PostgreSQL/MySQL)  
- **Authentication:** Django Auth System  

---

## 🚀 Installation & Run  

### 1️⃣ Clone the repository  
```bash
git clone https://github.com/your-username/hospital-queue-management.git
cd hospital-queue-management
2️⃣ Create & activate virtual environment
bash
Copy code
python -m venv venv
source venv/bin/activate   # for Linux/Mac
venv\Scripts\activate      # for Windows
3️⃣ Install dependencies
bash
Copy code
pip install -r requirements.txt
4️⃣ Run database migrations
bash
Copy code
python manage.py makemigrations
python manage.py migrate
5️⃣ Create a superuser (Admin)
bash
Copy code
python manage.py createsuperuser
6️⃣ Run the development server
bash
Copy code
python manage.py runserver
Now open http://127.0.0.1:8000/ in your browser 🎉
