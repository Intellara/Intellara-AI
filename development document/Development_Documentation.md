# Intellara-AI Development Documentation

## Project Overview

Intellara-AI is an advanced AI-powered application that combines a modern web interface with sophisticated backend services. The project follows a full-stack architecture with specialized AI agents working together to provide comprehensive educational support and services.

### Mission
The system is designed to democratize education and technology for all students, aligning with Intellara.org's mission to make education accessible to everyone.

## Architecture Overview

### Client Application
The client application showcases Intellara.org's mission-centric UI and features a fully interactive "Conversation Studio" chat surface that connects to the FastAPI multi-agent backend.

#### Client Features
- **Mission hero:** Animated gradient hero explaining the agent mesh and key metrics.
- **Conversation Studio:** Rich chat interface with follow-up suggestions, confidence disclosures, and live status states.
- **Architecture storytelling:** Sections that highlight orchestrator steps, agent spectrum, and design pillars.
- **Tailwind v4 design system:** Custom OKLCH palette defined in `app/globals.css`.

### Server Application
The server application implements a sophisticated, command-driven multi-agent system with the following specialized agents:

1. **Intent Analyzer Agent**: Analyzes user input to determine intent and select appropriate agents
2. **Education Advisor Agent**: Provides educational advice, study guidance, and learning path suggestions
3. **Course & Certification Agent**: Handles course enrollment, certification information, and verification
4. **Product Recommendation Agent**: Recommends free software products and tools that solve real-world problems
5. **Technical Support Agent**: Provides troubleshooting assistance and support
6. **General Knowledge / FAQ Agent**: Handles general questions and frequently asked questions
7. **System Orchestrator Agent**: Coordinates between all agents and manages the overall workflow

## Setup and Installation

### Prerequisites

#### Client Prerequisites
- Node.js (v16 or higher)
- npm, yarn, pnpm, or bun
- Git

#### Server Prerequisites
- Python 3.14+
- uv package manager

### Installation Process

#### Client Setup
1. Navigate to the client directory: `cd client`
2. Install dependencies: `npm install` (or `bun install`, `pnpm install`, `yarn install`)
3. Create environment file: `client/.env.local` with the following content:
   ```env
   NEXT_PUBLIC_API_BASE=http://localhost:8000
   NEXT_PUBLIC_SUPABASE_URL=https://YOUR_PROJECT.supabase.co
   NEXT_PUBLIC_SUPABASE_ANON_KEY=YOUR_SUPABASE_ANON_KEY
   ```

#### Server Setup
1. Navigate to the server directory: `cd server`
2. Install dependencies: `uv sync`
3. Create environment file: `.env` with the following content:
   ```env
   OPENROUTER_API_KEY=your_openrouter_api_key
   OPENROUTER_MODEL=openai/gpt-4o
   SUPABASE_URL=your_supabase_url
   SUPABASE_KEY=your_supabase_key
   DEBUG=True
   ```

## Running the Applications

### Client Development
```bash
npm run dev
# or bun dev / pnpm dev / yarn dev
```
Then visit [http://localhost:3000](http://localhost:3000)

### Server Development
```bash
# Development mode
uv run python main.py

# Or using uvicorn directly
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

## Project Structure

### Client Structure
- `app/page.tsx`: Landing page layout + sections.
- `app/auth/page.tsx`: Supabase sign-in/sign-up portal.
- `components/chat-panel.tsx`: Chat experience & API calls.
- `components/forms/auth-form.tsx`: Shared email/password auth UI.
- `components/providers/auth-provider.tsx`: Supabase session context.
- `components/session/session-badge.tsx`: Header status + sign out.
- `app/globals.css`: Tailwind theme variables and base styles.
- `lib/utils.ts`: `cn` utility.
- `lib/supabase-client.ts`: Browser Supabase client factory.

### Server Structure
The server follows a multi-agent architecture with modular, scalable design that's easy to extend and maintain.

## API Endpoints

### Server API Endpoints
- `GET /` - Root endpoint with system information
- `POST /chat` - Main chat endpoint for user interactions
- `GET /health` - Health check endpoint

## Database and Authentication

The system integrates with Supabase for:
- User authentication and management
- Storing chat interactions
- Managing course enrollments
- Handling certification data

## Deployment

### Client Deployment
Build and serve like any Next.js app:
```bash
npm run build
npm run start
```
Deploy on Vercel or any Node-friendly platform. Remember to set environment variables in the hosting environment.

### Server Deployment
The server can be deployed on any platform that supports Python applications, with proper configuration of environment variables and database connections.

## Key Technologies

### Client Technologies
- Next.js
- React
- TypeScript
- Tailwind CSS (v4)
- Supabase

### Server Technologies
- Python 3.14+
- FastAPI
- uv package manager
- OpenRouter API
- Supabase

## Contributing

We welcome contributions that align with our mission to democratize education. The project follows best practices for security, performance, and maintainability, making it suitable for community contributions that support the educational mission.

## Additional Notes

All three environment variables (NEXT_PUBLIC_API_BASE, NEXT_PUBLIC_SUPABASE_URL, NEXT_PUBLIC_SUPABASE_ANON_KEY) are required for the client application. Without Supabase keys, the app will throw during initialization.