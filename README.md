# 🎓 SnapClass – AI-Powered Smart Attendance System

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Frontend-Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" />
  <img src="https://img.shields.io/badge/Database-Supabase-3FCF8E?style=for-the-badge&logo=supabase&logoColor=white" />
  <img src="https://img.shields.io/badge/AI-Computer%20Vision%20%7C%20Voice%20AI-purple?style=for-the-badge" />
</p>

<p align="center">
  <b>Revolutionizing Classroom Attendance with Computer Vision, Voice Biometrics, and Intelligent Automation.</b>
</p>

<p align="center">
  🌐 <a href="https://snapclass-ai-powered-smart-attendance-system.streamlit.app/"><b>Live Application</b></a>
  &nbsp; • &nbsp;
  📂 <a href="https://github.com/heerify15/SnapClass"><b>GitHub Repository</b></a>
  &nbsp; • &nbsp;
  🖥️ <a href="https://snap-class-landing-page-jet-three.vercel.app/"><b>Landing Page Website</b></a>
</p>

---

## 📌 Overview

**SnapClass** is an AI-powered smart attendance management system designed to eliminate traditional manual roll calls through automated biometric identification.

The platform integrates **Computer Vision, Face Recognition, Voice Biometrics, and QR-based enrollment** to provide an intelligent classroom attendance experience.

With dedicated interfaces for teachers and students, SnapClass simplifies classroom management, automates attendance identification, and provides centralized attendance tracking.

Instead of manually calling student names, teachers can use classroom images or voice recordings to identify enrolled students and generate attendance records.

## ✨ Key Features

### 👨‍🏫 1. Teacher Portal

A dedicated dashboard that enables teachers to manage classroom activities efficiently.

- **Teacher Authentication:** Secure registration and login with password hashing.
- **Subject Management:** Create, manage, and organize classroom subjects.
- **Student Management:** View and manage enrolled students.
- **QR-Based Sharing:** Generate QR codes and shareable enrollment links.
- **AI Face Attendance:** Identify multiple students using classroom photographs.
- **AI Voice Attendance:** Identify students through voice biometrics.
- **Attendance Review:** Review and verify AI-generated attendance before saving.
- **Attendance Records:** Access historical attendance information.

### 🎓 2. Student Portal

A dedicated interface that simplifies student registration and attendance tracking.

- **FaceID Login:** Authenticate students using facial recognition.
- **Biometric Registration:** Register facial and voice biometric information.
- **Smart Enrollment:** Join subjects using unique subject codes.
- **QR Enrollment:** Join classrooms through shared QR codes.
- **Student Dashboard:** View enrolled subjects and personal information.
- **Attendance Tracking:** Monitor individual attendance records.

### 📸 3. AI Face Recognition

SnapClass uses computer vision to identify students from classroom photographs.

**Workflow:**

1. Teacher selects a subject.
2. Teacher captures or uploads classroom photographs.
3. The face recognition pipeline processes the images.
4. Detected faces are converted into numerical embeddings.
5. Facial embeddings are compared against registered student profiles.
6. Recognized students are presented for attendance verification.
7. Teacher reviews the results and confirms attendance.
8. Verified attendance records are stored in Supabase.

### 🎙️ 4. AI Voice Recognition

SnapClass also supports voice-based student identification.

**Workflow:**

1. Teacher selects a subject.
2. Classroom audio is recorded or uploaded.
3. Audio preprocessing prepares the recording for analysis.
4. Voice embeddings are extracted from speech segments.
5. Extracted voice representations are compared against registered student voice profiles.
6. Matching students are identified.
7. Teacher reviews and confirms the generated attendance.

### 📱 5. QR-Based Enrollment

- Generate unique subject enrollment codes.
- Create QR codes for convenient classroom access.
- Share enrollment links with students.
- Simplify the student enrollment process.

### 🔐 6. Database & Authentication

- Supabase-powered PostgreSQL database.
- Centralized student, teacher, subject, and attendance management.
- Bcrypt-based password hashing for teacher authentication.
- Persistent storage of biometric representations.

---

## 🧠 AI & Machine Learning Architecture

SnapClass combines multiple AI components to support biometric identification.

| Component | Purpose |
|---|---|
| Face Recognition | Facial identification and student verification |
| Face Embeddings | Numerical representation of facial features |
| Voice Recognition | Speaker identification |
| Voice Embeddings | Numerical representation of voice characteristics |
| Audio Processing | Preparation and segmentation of audio |
| Similarity Matching | Comparison of registered and extracted biometric representations |

### Face Recognition Pipeline

```text
       Classroom Photograph
                |
                v
         Image Processing
                |
                v
          Face Detection
                |
                v
       Face Embedding Extraction
                |
                v
       Registered Face Profiles
                |
                v
        Similarity Matching
                |
                v
       Student Identification
                |
                v
        Attendance Review
                |
                v
         Supabase Database
```

### Voice Recognition Pipeline

```text
         Classroom Audio
                |
                v
         Audio Processing
                |
                v
        Speech Segmentation
                |
                v
       Voice Embedding Extraction
                |
                v
       Registered Voice Profiles
                |
                v
         Speaker Matching
                |
                v
       Student Identification
                |
                v
        Attendance Review
                |
                v
         Supabase Database
```

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend Framework | Streamlit |
| Database | Supabase / PostgreSQL |
| Computer Vision | OpenCV, Dlib-based face processing |
| Face Recognition | Facial embeddings and recognition pipeline |
| Voice Recognition | Resemblyzer, Librosa |
| Machine Learning | NumPy, Scikit-learn |
| Authentication | Bcrypt |
| QR Code Generation | Segno |
| Deployment | Streamlit Community Cloud |
| Version Control | Git & GitHub |

---

## 🏗️ Project Architecture

SnapClass follows a modular architecture that separates application screens, reusable components, database operations, and AI processing pipelines.

### 📂 Project Structure

```text
SNAPCLASS/
│
├── app.py
├── requirements.txt
│
├── src/
│   │
│   ├── components/
│   │   ├── header.py
│   │   ├── footer.py
│   │   ├── subject_card.py
│   │   └── dialogs files
│   │
│   ├── database/
│   │   ├── config.py
│   │   └── db.py
│   │   └── DBMS_Queries.txt
│   │
│   ├── pipelines/
│   │   ├── face_pipeline.py
│   │   └── voice_pipeline.py
│   │
│   ├── screens/
│   │   ├── home_screen.py
│   │   ├── teacher_screen.py
│   │   └── student_screen.py
│   │
│   └── ui/
│       └── base_layout.py
│
├── .gitignore
│
└── README.md
```

### Architecture Responsibilities

| Module | Responsibility |
|---|---|
| `app.py` | Application entry point and navigation |
| `components/` | Reusable interface components and dialogs |
| `database/` | Supabase configuration and database operations |
| `pipelines/` | Face and voice recognition processing |
| `screens/` | Home, teacher, and student interfaces |
| `ui/` | Shared layouts, styling, and UI configuration |

---

## 🗄️ Database Design

SnapClass uses **Supabase (PostgreSQL)** for persistent data management.

### Main Database Tables

| Table | Purpose |
|---|---|
| `teachers` | Teacher account information |
| `students` | Student profiles and biometric representations |
| `subjects` | Subject and classroom information |
| `subject_students` | Student-subject enrollment relationships |
| `attendance_logs` | Attendance records and timestamps |

### Database Relationships

```text
             TEACHERS
                 |
                 | 1:N
                 |
              SUBJECTS
                 |
                 | 1:N
                 |
          SUBJECT_STUDENTS
                 |
                 | N:1
                 |
             STUDENTS
                 |
                 |
          ATTENDANCE_LOGS
```

---

## 🚀 Getting Started

Follow these instructions to run SnapClass locally.

### 1. Clone the Repository

```bash
git clone https://github.com/heerify15/SnapClass.git
```

### 2. Navigate to the Project Directory

```bash
cd SnapClass
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment.

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Supabase

SnapClass requires Supabase credentials to connect to its PostgreSQL database.

Create the following configuration file locally:

```text
.streamlit/secrets.toml
```

Add your Supabase credentials:

```toml
SUPABASE_URL = "YOUR_SUPABASE_URL"
SUPABASE_KEY = "YOUR_SUPABASE_KEY"
```

Replace the placeholder values with your actual Supabase project credentials.

### 6. Run the Application

```bash
streamlit run app.py
```

### 7. Access SnapClass

Open the local URL provided by Streamlit:

```text
http://localhost:8501
```

---

## ☁️ Deployment

The main SnapClass application is deployed using **Streamlit Community Cloud**.

🌐 **Live Application:**

https://snapclass-ai-powered-smart-attendance-system.streamlit.app/

The landing page is maintained separately and deployed through Vercel.

🌍 **Landing Website:**

https://snap-class-landing-page-jet-three.vercel.app/

---

## 🔒 Security & Privacy Considerations

- Teacher passwords are hashed using bcrypt.
- Supabase is used for centralized data persistence.
- Biometric representations are associated with registered student profiles.
- AI-generated attendance should be reviewed before final submission.
- Database credentials must be stored securely and never exposed in public repositories.

Biometric data is sensitive information. Appropriate consent, access controls, retention policies, and database security rules should be implemented before institutional or production use.

---

## 🎯 Project Objective

SnapClass was developed to explore how Artificial Intelligence and biometric technologies can solve practical problems in educational institutions.

The project brings together multiple areas of software engineering and AI:

```text
       Computer Vision
              +
        Voice Biometrics
              +
       Machine Learning
              +
       Database Systems
              +
      Application Development
              |
              v
           SNAPCLASS
              |
              v
   Intelligent Attendance Management
```

Rather than building isolated machine learning models, SnapClass integrates AI pipelines into a functional application with dedicated user workflows and persistent database management.

---

## 👨‍💻 Developer

**Heer D. Shah**

Computer Science & Engineering – AI/ML Undergraduate

- GitHub: [@heerify15](https://github.com/heerify15)
- Main Repository: [SnapClass](https://github.com/heerify15/SnapClass)
- Live Application: [SnapClass](https://snapclass-ai-powered-smart-attendance-system.streamlit.app/)
- Landing Page: [SnapClass Website](https://snap-class-landing-page-jet-three.vercel.app/)

---

<p align="center">
  <b>SnapClass – Making Classroom Attendance Smarter, Faster, and More Intelligent.</b>
</p>

<p align="center">
  Built with ❤️ by Heer Shah
</p>
