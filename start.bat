start "Backend Server" cmd /k "call venv\Scripts\activate && uvicorn backend.main:app --reload --port 8000"

timeout /t 3

start "Frontend App" cmd /k "call venv\Scripts\activate && streamlit run frontend\app.py"

pause