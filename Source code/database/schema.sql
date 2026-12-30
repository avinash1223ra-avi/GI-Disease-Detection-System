-- GI Disease Detection System Database Schema

-- Users Table
CREATE TABLE users (
    user_id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    role VARCHAR(30) NOT NULL CHECK (role IN ('doctor', 'admin', 'technician')),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    last_login TIMESTAMP,
    is_active BOOLEAN DEFAULT TRUE
);

-- Patients Table
CREATE TABLE patients (
    patient_id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    age INTEGER CHECK (age > 0 AND age < 150),
    gender VARCHAR(10) CHECK (gender IN ('male', 'female', 'other')),
    phone VARCHAR(15),
    email VARCHAR(100),
    created_by INTEGER REFERENCES users(user_id),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Scans Table
CREATE TABLE scans (
    scan_id SERIAL PRIMARY KEY,
    patient_id INTEGER REFERENCES patients(patient_id),
    uploaded_by INTEGER REFERENCES users(user_id),
    image_path TEXT NOT NULL,
    scan_type VARCHAR(20) CHECK (scan_type IN ('image', 'video')),
    file_size INTEGER,
    status VARCHAR(20) DEFAULT 'pending' CHECK (status IN ('pending', 'processing', 'completed', 'failed')),
    uploaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Disease Predictions Table
CREATE TABLE disease_predictions (
    prediction_id SERIAL PRIMARY KEY,
    scan_id INTEGER REFERENCES scans(scan_id),
    disease_name VARCHAR(100) NOT NULL,
    confidence_score FLOAT CHECK (confidence_score >= 0 AND confidence_score <= 1),
    severity FLOAT CHECK (severity >= 0 AND severity <= 10),
    bounding_box JSON, -- Store bounding box coordinates
    predicted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Explainability Table
CREATE TABLE explainability (
    explanation_id SERIAL PRIMARY KEY,
    prediction_id INTEGER REFERENCES disease_predictions(prediction_id),
    heatmap_path TEXT NOT NULL,
    explanation_method VARCHAR(50) DEFAULT 'grad_cam',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Reports Table
CREATE TABLE reports (
    report_id SERIAL PRIMARY KEY,
    scan_id INTEGER REFERENCES scans(scan_id),
    report_path TEXT NOT NULL,
    generated_by INTEGER REFERENCES users(user_id),
    generated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    report_type VARCHAR(20) DEFAULT 'pdf'
);

-- System Logs Table
CREATE TABLE system_logs (
    log_id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(user_id),
    action VARCHAR(100) NOT NULL,
    details TEXT,
    ip_address INET,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Disease Categories Table (for reference)
CREATE TABLE disease_categories (
    category_id SERIAL PRIMARY KEY,
    disease_name VARCHAR(100) UNIQUE NOT NULL,
    description TEXT,
    severity_range VARCHAR(20), -- e.g., "1-3", "4-7", "8-10"
    treatment_notes TEXT
);

-- Indexes for better performance
CREATE INDEX idx_users_email ON users(email);
CREATE INDEX idx_scans_patient_id ON scans(patient_id);
CREATE INDEX idx_scans_uploaded_by ON scans(uploaded_by);
CREATE INDEX idx_predictions_scan_id ON disease_predictions(scan_id);
CREATE INDEX idx_reports_scan_id ON reports(scan_id);
CREATE INDEX idx_logs_user_id ON system_logs(user_id);
CREATE INDEX idx_logs_timestamp ON system_logs(timestamp);

-- Insert default admin user (password: admin123 - hashed)
INSERT INTO users (name, email, password, role) VALUES 
('System Admin', 'admin@gidiagnosis.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBPj3bp.Gm.F5e', 'admin');

-- Insert sample disease categories
INSERT INTO disease_categories (disease_name, description, severity_range) VALUES 
('Polyps', 'Abnormal tissue growths in the colon', '1-5'),
('Ulcerative Colitis', 'Inflammatory bowel disease', '3-8'),
('Esophagitis', 'Inflammation of the esophagus', '2-6'),
('Normal', 'Healthy tissue with no abnormalities', '0'),
('Hemorrhoids', 'Swollen veins in the rectum or anus', '1-4'),
('Crohns Disease', 'Chronic inflammatory bowel disease', '4-9');