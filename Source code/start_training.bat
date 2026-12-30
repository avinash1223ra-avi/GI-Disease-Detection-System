@echo off
echo ========================================
echo GI Disease AI Model Training
echo ========================================
echo.
echo This will train your AI model with 4 diseases
echo Time required: 2-3 hours total
echo - Download: 30 minutes (2.3 GB)
echo - Training: 1-2 hours (automatic)
echo.
echo Press Ctrl+C to cancel, or
pause

echo.
echo ========================================
echo Step 1: Installing Requirements
echo ========================================
pip install -r requirements_training.txt
if errorlevel 1 (
    echo.
    echo ERROR: Failed to install requirements
    echo Please check your Python installation
    pause
    exit /b 1
)

echo.
echo ========================================
echo Step 2: Downloading Kvasir Dataset
echo ========================================
echo This will download 2.3 GB (takes ~30 minutes)
echo.
python download_kvasir_dataset.py
if errorlevel 1 (
    echo.
    echo ERROR: Failed to download dataset
    echo Please check your internet connection
    pause
    exit /b 1
)

echo.
echo ========================================
echo Step 3: Organizing Images
echo ========================================
python organize_kvasir.py kvasir-dataset-v2
if errorlevel 1 (
    echo.
    echo ERROR: Failed to organize images
    pause
    exit /b 1
)

echo.
echo ========================================
echo Step 4: Verifying Dataset
echo ========================================
python verify_dataset.py
if errorlevel 1 (
    echo.
    echo WARNING: Dataset verification failed
    echo Continuing anyway...
)

echo.
echo ========================================
echo Step 5: Training AI Model
echo ========================================
echo This will take 1-2 hours
echo You can minimize this window and do other work
echo DO NOT close this window!
echo.
python train_gi_model.py
if errorlevel 1 (
    echo.
    echo ERROR: Training failed
    pause
    exit /b 1
)

echo.
echo ========================================
echo SUCCESS! Training Complete!
echo ========================================
echo.
echo Your AI model is ready!
echo.
echo Next steps:
echo 1. Open: Source code\web\index.html
echo 2. Upload test images
echo 3. See accurate disease detection!
echo.
echo Model files created:
echo - gi_disease_model.h5
echo - Source code\web\models\gi_disease_model\
echo.
pause
