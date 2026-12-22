# ☁️ Secure-Cloud

A secure cloud storage application featuring hybrid encryption, JWT authentication, file deduplication and cloud-based storage.

## 🌐 Live Demo

- [Launch Secure-Cloud](https://secure-cloud-frontend.vercel.app/)
- [Backend API Documentation](https://secure-cloud-backend.vercel.app/docs)

## 📖 Project Overview

Secure-Cloud is a full-stack cloud storage application designed to protect user files through encryption before storing them in the cloud.

It was developed collaboratively as a Computer Engineering mini-project and subsequently enhanced with security improvements, cloud configuration and live deployment.

## ✨ Key Features

- User registration and login
- JWT-based authentication
- Password hashing
- Hybrid AES-128 and RSA encryption
- Secure file upload and download
- SHA-256 file deduplication
- Perceptual image hashing
- User-specific file access
- Private cloud storage
- Storage usage tracking
- File deletion and management
- Animated introduction and interactive dashboard



## 📸 Application Screenshots

### 1. Animated Introduction

![Intro Animation](screenshots/intro.png)

### 2. User Authentication

| Login Page | Registration Page |
|---|---|
| ![Login](screenshots/login.png) | ![Registration](screenshots/register.png) |

### 3. Dashboard

![Dashboard](screenshots/dashboard.png)

### 4. File Management

![Uploaded Files](screenshots/all%20files.png)

### 5. File Upload and Deduplication

| Successful Upload | Duplicate Detection |
|---|---|
| ![Upload Success](screenshots/upload.png) | ![Duplicate Detection](screenshots/deduplication.png) |

### 6. File Deletion

| Delete Confirmation | Successful Deletion |
|---|---|
| ![Delete Confirmation](screenshots/delete%20alert.png) | ![Delete Success](screenshots/delete%20success.png) |

## Backend & Security Implementation

### 1. Secure Password Storage — MongoDB Atla

User passwords are hashed using PBKDF2-SHA256 before being stored in MongoDB Atlas.

![Password Hashing](./screenshots/mongodb-password-hash.png)

### 2. MongoDB Atlas — File Deduplication

SHA-256 and perceptual hashing are used to detect duplicate files and visually similar images.

![File Deduplication](./screenshots/mongodb-file-metadata.png)

### 3. Supabase — Encrypted Cloud Storage

### Supabase — Encrypted Cloud Storage

Encrypted files are stored in Supabase Storage using unique
object identifiers (UUIDs) instead of their original filenames.

![Supabase Cloud Storage](screenshots/supabase-cloud-storage.png)

### 4. Supabase — Private Bucket Configuration

The storage bucket is configured as private to prevent unrestricted public access.

![Private Bucket](./screenshots/supabase-private-bucket.png)

---

> **Security Note:** Sensitive database values have been redacted from the screenshots. These demonstrations illustrate the implemented security mechanisms and cloud infrastructure, rather than an independent security audit.

---


## 🛠️ Technology Stack

| Component       | Technology                 |
| --------------- | -------------------------- |
| Frontend        | HTML, CSS, JavaScript      |
| Backend         | Python, FastAPI            |
| Database        | MongoDB Atlas              |
| Cloud Storage   | Supabase Storage           |
| Encryption      | Fernet (AES-128), RSA-OAEP |
| Authentication  | JWT, PBKDF2-SHA256         |
| Deployment      | Vercel                     |
| Version Control | Git, GitHub                |

## 🏗️ System Architecture

```text
                User / Browser
                       |
              Vercel Frontend
            HTML / CSS / JavaScript
                       |
                 HTTPS REST API
                       |
              Vercel Backend
                Python / FastAPI
                       |
        Authentication & Encryption
                       |
           +-----------+-----------+
           |                       |
      MongoDB Atlas          Supabase Storage
      Users & Metadata       Encrypted Files
```

## 🔐 Security Workflow

1. The user logs in and receives a JWT access token.
2. The backend validates the token before allowing protected operations.
3. Uploaded files are checked for duplicates.
4. File contents are encrypted using Fernet symmetric encryption.
5. The symmetric encryption key is protected using RSA encryption.
6. Encrypted files are stored in a private Supabase storage bucket.
7. File metadata is stored in MongoDB Atlas.
8. Authorized users can retrieve and decrypt their files through the backend.

Sensitive credentials and encryption keys are managed through environment variables.


## 📁 Project Structure

```text
Secure-Cloud/
│
├── backend/
│   ├── app.py
│   ├── auth.py
│   ├── cloud.py
│   ├── database.py
│   ├── encryption.py
│   ├── image_dedup.py
│   └── requirements.txt
│
├── frontend/
│   ├── assets/
│   │   └── images/
│   │       ├── bg.png
│   │       └── cloud.png
│   ├── css/
│   │   ├── auth.css
│   │   ├── dashboard.css
│   │   └── style.css
│   ├── js/
│   │   ├── auth.js
│   │   ├── dashboard.js
│   │   └── main.js
│   ├── dashboard.html
│   ├── index.html
│   └── login.html
│
├── screenshots/
│   ├── intro.png
│   ├── login.png
│   ├── register.png
│   ├── dashboard.png
│   ├── all files.png
│   ├── upload.png
│   ├── deduplication.png
│   ├── delete alert.png
│   └── delete success.png
│
├── .gitignore
└── README.md
```


## ⚙️ Local Installation

### Clone the repository

```bash
git clone https://github.com/dhammekj/Secure-Cloud.git
cd Secure-Cloud
```

### Backend setup

```bash
cd backend
python -m venv venv
```

Activate the virtual environment and install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file inside the backend directory with the following variables:

```env
MONGO_URL=your_mongodb_connection_string
SUPABASE_URL=your_supabase_project_url
SUPABASE_KEY=your_supabase_server_key
JWT_SECRET_KEY=your_jwt_secret
RSA_PRIVATE_KEY=your_base64_encoded_rsa_private_key
```

Configure a private Supabase storage bucket named `securecloud-files`.

Start the backend:

```bash
python -m uvicorn app:app --reload
```

### Frontend setup

Open a separate terminal:

```bash
cd frontend
python -m http.server 5500
```

For local backend development, update the API base URL in `auth.js` and `dashboard.js` to:

```javascript
const API_BASE = "http://127.0.0.1:8000";
```

Open `http://localhost:5500/` in your browser.

## 🚀 Cloud Deployment

The frontend and backend are deployed independently on Vercel, with MongoDB Atlas providing database services and Supabase providing private object storage.

## 📌 Current Limitations

- Maximum individual file upload size: 3 MiB.
- Storage quota: 100 MiB per user.
- Subject to cloud provider free-tier limitations.
- Designed as an academic project and not independently security-audited.

## 🔮 Future Enhancements

- Large-file upload support
- Multi-factor authentication
- API rate limiting
- Secure file sharing
- Automated testing and CI/CD improvements
- Cloud monitoring and logging

## Project Background

Secure-Cloud was originally developed collaboratively as a
Computer Engineering mini-project.

This repository includes subsequent security improvements,
UI enhancements, cloud configuration, documentation,
and live deployment completed by Dhammek Jadhav.

## 🎓 Learning Outcomes

- Full-stack application development
- Cloud infrastructure integration
- REST API development
- Cryptography and secure storage
- Authentication and authorization
- Environment variable management
- Cloud deployment and version control
