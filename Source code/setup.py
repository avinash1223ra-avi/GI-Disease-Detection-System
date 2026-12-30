#!/usr/bin/env python3
"""
Setup script for GI Disease Detection System
This script helps set up the development environment
"""

import os
import subprocess
import sys
from pathlib import Path

def run_command(command, cwd=None):
    """Run a shell command and return the result"""
    try:
        result = subprocess.run(command, shell=True, cwd=cwd, capture_output=True, text=True)
        if result.returncode != 0:
            print(f"Error running command: {command}")
            print(f"Error: {result.stderr}")
            return False
        return True
    except Exception as e:
        print(f"Exception running command {command}: {e}")
        return False

def setup_backend():
    """Set up the backend environment"""
    print("Setting up backend...")
    
    # Create virtual environment
    if not os.path.exists("backend/venv"):
        print("Creating virtual environment...")
        if not run_command("python -m venv venv", cwd="backend"):
            return False
    
    # Install requirements
    print("Installing Python dependencies...")
    pip_cmd = "venv\\Scripts\\pip" if os.name == 'nt' else "venv/bin/pip"
    if not run_command(f"{pip_cmd} install -r requirements.txt", cwd="backend"):
        return False
    
    # Create necessary directories
    os.makedirs("backend/uploads", exist_ok=True)
    os.makedirs("backend/reports", exist_ok=True)
    os.makedirs("ai-model/models", exist_ok=True)
    
    print("Backend setup completed!")
    return True

def setup_frontend():
    """Set up the frontend environment"""
    print("Setting up frontend...")
    
    # Install npm dependencies
    print("Installing Node.js dependencies...")
    if not run_command("npm install", cwd="frontend"):
        return False
    
    print("Frontend setup completed!")
    return True

def create_env_file():
    """Create environment file from template"""
    if not os.path.exists(".env"):
        print("Creating .env file...")
        with open(".env.example", "r") as template:
            content = template.read()
        
        with open(".env", "w") as env_file:
            env_file.write(content)
        
        print("Created .env file. Please update it with your database credentials.")
    else:
        print(".env file already exists.")

def main():
    """Main setup function"""
    print("=== GI Disease Detection System Setup ===")
    print()
    
    # Check if we're in the right directory
    if not os.path.exists("backend") or not os.path.exists("frontend"):
        print("Error: Please run this script from the project root directory.")
        sys.exit(1)
    
    # Create environment file
    create_env_file()
    
    # Setup backend
    if not setup_backend():
        print("Backend setup failed!")
        sys.exit(1)
    
    # Setup frontend
    if not setup_frontend():
        print("Frontend setup failed!")
        sys.exit(1)
    
    print()
    print("=== Setup Complete! ===")
    print()
    print("Next steps:")
    print("1. Update the .env file with your database credentials")
    print("2. Set up PostgreSQL database and run the schema.sql")
    print("3. Start the backend: cd backend && python app.py")
    print("4. Start the frontend: cd frontend && npm start")
    print("5. Access the application at http://localhost:3000")
    print()
    print("Default login credentials:")
    print("Email: admin@gidiagnosis.com")
    print("Password: admin123")

if __name__ == "__main__":
    main()