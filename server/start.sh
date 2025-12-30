#!/bin/bash
# Startup script for Intellara.org Agentic AI Chatbot

echo "Starting Intellara.org Agentic AI Chatbot..."

# Check if .env file exists
if [ ! -f ".env" ]; then
    echo "Warning: .env file not found. Please create one based on .env.example"
    echo "Using environment variables or default settings..."
fi

# Run the application
uvicorn main:app --reload --host 0.0.0.0 --port 8000

echo "Application stopped."