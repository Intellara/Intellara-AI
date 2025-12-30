@echo off
echo Starting Intellara.org Agentic AI Chatbot...

REM Check if .env file exists
if not exist ".env" (
    echo Warning: .env file not found. Please create one based on .env.example
    echo Using environment variables or default settings...
)

REM Run the application
uvicorn main:app --reload --host 0.0.0.0 --port 8000

echo Application stopped.
pause