# Quick Start Guide - GI Disease Detection System

## 🚀 Demo Mode (Easiest Way to Run)

### Prerequisites
- Python 3.7+ installed
- Node.js 16+ installed

### Steps to Run Demo

1. **Double-click `start_demo.bat`** (Windows)
   - This will automatically set up and start both backend and frontend
   - No database setup required!

2. **Wait for both servers to start**
   - Backend: http://localhost:5000
   - Frontend: http://localhost:3000

3. **Open your browser and go to http://localhost:3000**

4. **Login with demo credentials:**
   - Email: `admin@gidiagnosis.com`
   - Password: `admin123`

### Demo Features Available
- ✅ User authentication
- ✅ Dashboard with mock statistics
- ✅ File upload simulation
- ✅ AI disease detection (mock results)
- ✅ Report generation (demo)
- ✅ Admin panel
- ✅ All UI components working

## 🔧 Full Setup (With Database)

If you want the complete system with PostgreSQL:

1. **Install PostgreSQL** and create database `gi_disease_db`

2. **Run setup script:**
   ```bash
   python setup.py
   ```

3. **Update .env file** with your database credentials

4. **Run database schema:**
   ```bash
   psql -d gi_disease_db -f database/schema.sql
   ```

5. **Start the application:**
   ```bash
   # Backend
   cd backend
   venv\Scripts\python app.py
   
   # Frontend (new terminal)
   cd frontend
   npm start
   ```

## 📱 Using the Application

### 1. Dashboard
- View system statistics
- See recent scans and activity
- Monitor disease distribution

### 2. Upload Files
- Upload medical images (JPG, PNG)
- Upload videos (MP4, AVI, MOV)
- Enter patient information

### 3. Disease Detection
- Start AI analysis on uploaded scans
- View confidence scores and severity levels
- See explainable AI heatmaps (mock)

### 4. Reports
- Generate PDF reports
- Download diagnostic summaries
- View historical reports

### 5. Admin Panel (Admin users only)
- Manage users
- View system statistics
- Monitor activity logs
- Configure system settings

## 🎯 Demo Workflow

1. **Login** with admin credentials
2. **Go to Upload** page
3. **Select any image file** (the system will simulate analysis)
4. **Enter patient name** and click "Upload & Analyze"
5. **View results** on the Detection page
6. **Generate report** to see PDF output simulation

## 🛠 Troubleshooting

### Backend won't start
- Check if Python is installed: `python --version`
- Check if port 5000 is available
- Look at the backend terminal for error messages

### Frontend won't start
- Check if Node.js is installed: `node --version`
- Check if port 3000 is available
- Run `npm install` in the frontend directory

### Can't login
- Use exact credentials: `admin@gidiagnosis.com` / `admin123`
- Check if backend is running on port 5000
- Clear browser cache and try again

## 📋 Project Structure

```
gi-disease-detection/
├── backend/           # Python Flask API
├── frontend/          # React.js UI
├── ai-model/          # AI components
├── database/          # Database schema
├── docs/              # Documentation
├── deployment/        # Docker configs
├── start_demo.bat     # Quick demo launcher
└── README.md          # Project overview
```

## 🎓 For B-Tech Submission

This project demonstrates:
- **Full-stack development** (Python + React)
- **AI/ML integration** (YOLOv8 + Grad-CAM)
- **Database design** (PostgreSQL)
- **API development** (REST APIs)
- **User authentication** (JWT)
- **File handling** (Upload/Download)
- **Report generation** (PDF)
- **Responsive UI** (Modern design)
- **Deployment** (Docker ready)

The demo mode allows you to showcase all features without complex setup, perfect for presentations and demonstrations.

## 📞 Support

If you encounter any issues:
1. Check the terminal outputs for error messages
2. Ensure all prerequisites are installed
3. Try the demo mode first before full setup
4. Check firewall settings for ports 3000 and 5000