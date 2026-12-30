# Project Structure Overview

## Directory Layout

```
gi-disease-detection/
├── backend/                    # Python Flask/FastAPI backend
│   ├── app/
│   │   ├── __init__.py
│   │   ├── models/            # Database models
│   │   ├── routes/            # API endpoints
│   │   ├── services/          # Business logic
│   │   └── utils/             # Helper functions
│   ├── migrations/            # Database migrations
│   ├── requirements.txt
│   └── config.py
├── frontend/                   # React.js frontend
│   ├── public/
│   ├── src/
│   │   ├── components/        # React components
│   │   ├── pages/             # Page components
│   │   ├── services/          # API calls
│   │   └── utils/             # Helper functions
│   ├── package.json
│   └── package-lock.json
├── ai-model/                   # AI/ML components
│   ├── models/                # Trained models
│   ├── training/              # Training scripts
│   ├── inference/             # Prediction logic
│   └── explainability/        # Grad-CAM implementation
├── database/                   # Database setup
│   ├── schema.sql             # Database schema
│   ├── migrations/            # Migration files
│   └── seed_data.sql          # Sample data
├── docs/                       # Documentation
│   ├── api_documentation.md
│   ├── user_manual.md
│   └── technical_specs.md
├── deployment/                 # Deployment configs
│   ├── docker-compose.yml
│   ├── Dockerfile.backend
│   └── Dockerfile.frontend
├── tests/                      # Test files
├── .env.example               # Environment variables template
├── .gitignore
└── README.md
```

## Key Components

1. **Authentication System**: Secure login with role-based access
2. **Image/Video Upload**: Multi-format support with validation
3. **AI Processing**: YOLOv8m integration with real-time analysis
4. **Explainable AI**: Grad-CAM heatmap generation
5. **Report Generation**: Automated PDF creation
6. **Admin Panel**: User and system management
7. **Database**: PostgreSQL with comprehensive schema