# Intellara.org Agentic AI Chatbot

## Overview

The Intellara.org Agentic AI Chatbot is a sophisticated, command-driven multi-agent system designed to democratize education and technology for all students. This system implements a modular, scalable architecture with specialized AI agents that work together to provide comprehensive educational support.

## Architecture

The system follows a multi-agent architecture with the following specialized agents:

1. **Intent Analyzer Agent**: Analyzes user input to determine intent and select appropriate agents
2. **Education Advisor Agent**: Provides educational advice, study guidance, and learning path suggestions
3. **Course & Certification Agent**: Handles course enrollment, certification information, and verification
4. **Product Recommendation Agent**: Recommends free software products and tools that solve real-world problems
5. **Technical Support Agent**: Provides troubleshooting assistance and support
6. **General Knowledge / FAQ Agent**: Handles general questions and frequently asked questions
7. **System Orchestrator Agent**: Coordinates between all agents and manages the overall workflow

## Features

- **Free Education Focus**: All services align with Intellara's mission to democratize education
- **Multi-Agent Coordination**: Agents collaborate to provide comprehensive responses
- **OpenRouter Integration**: Leverages various LLMs for intelligent responses
- **Supabase Integration**: Handles authentication, database, and storage needs
- **Modular Design**: Clean, scalable architecture that's easy to extend
- **Production Ready**: Built with best practices for security, performance, and maintainability

## Setup

### Prerequisites

- Python 3.14+
- uv package manager

### Installation

1. Clone the repository
2. Install dependencies:
   ```bash
   uv sync
   ```
3. Set up environment variables (see `.env.example`)

### Environment Variables

Create a `.env` file with the following variables:

```env
OPENROUTER_API_KEY=your_openrouter_api_key
OPENROUTER_MODEL=openai/gpt-4o
SUPABASE_URL=your_supabase_url
SUPABASE_KEY=your_supabase_key
DEBUG=True
```

### Running the Application

```bash
# Development mode
uv run python main.py

# Or using uvicorn directly
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

## API Endpoints

- `GET /` - Root endpoint with system information
- `POST /chat` - Main chat endpoint for user interactions
- `GET /health` - Health check endpoint

## Supabase Integration

The system integrates with Supabase for:
- User authentication and management
- Storing chat interactions
- Managing course enrollments
- Handling certification data

## Contributing

We welcome contributions that align with our mission to democratize education. Please see our contribution guidelines for more information.

## License

This project is part of Intellara.org's commitment to open education and is available for use in alignment with our mission to democratize education and technology.