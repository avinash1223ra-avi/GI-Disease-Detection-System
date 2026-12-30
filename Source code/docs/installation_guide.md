# Installation Guide - GI Disease Detection System

## Prerequisites

- Python 3.9+
- Node.js 16+
- PostgreSQL 12+
- Docker (optional)

## Local Development Setup

### 1. Clone Repository

```bash
git clone <repository-url>
cd gi-disease-detection
```

### 2. Backend Setup

```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Set up environment variables
cp ../.env.example .env
# Edit .env with your database credentials
```

### 3. Database Setup

```bash
# Create PostgreSQL database
createdb gi_disease_db

# Run database schema
psql -d gi_disease_db -f ../database/schema.sql
```

### 4. Frontend Setup

```bash
# Navigate to frontend directory
cd ../frontend

# Install dependencies
npm install

# Set up environment variables
cp ../.env.example .env.local
# Edit .env.local with your API URL
```

### 5. AI Model Setup

```bash
# Create model directory
mkdir -p ai-model/models

# Download YOLOv8m model (or place your trained model)
# The system will use pre-trained YOLOv8m if custom model not found
```

## Running the Application

### Development Mode

1. **Start Backend:**
```bash
cd backend
python app.py
```

2. **Start Frontend:**
```bash
cd frontend
npm start
```

3. **Access Application:**
- Frontend: http://localhost:3000
- Backend API: http://localhost:5000

### Production with Docker

```bash
# Build and run all services
docker-compose -f deployment/docker-compose.yml up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down
```

## Default Login Credentials

- **Email:** admin@gidiagnosis.com
- **Password:** admin123
- **Role:** Admin

## Troubleshooting

### Common Issues

1. **Database Connection Error:**
   - Verify PostgreSQL is running
   - Check database credentials in .env

2. **Model Loading Error:**
   - Ensure YOLOv8 model is in ai-model/models/
   - Check model path in config.py

3. **Frontend API Connection:**
   - Verify backend is running on port 5000
   - Check REACT_APP_API_URL in .env.local

### Development Tips

- Use `flask db migrate` for database schema changes
- Run `npm run build` for production frontend build
- Check logs in `logs/` directory for debugging

## Next Steps

1. Replace demo AI model with trained GI disease model
2. Configure email settings for report sharing
3. Set up SSL certificates for production
4. Configure backup strategies for database