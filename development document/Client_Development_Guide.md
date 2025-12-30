# Intellara Agentic Frontend - Client Development Guide

## Overview
The client application showcases Intellara.org's mission-centric UI and features a fully interactive "Conversation Studio" chat surface that connects to the FastAPI multi-agent backend.

## Features

### Mission Hero
- Animated gradient hero section
- Explains the agent mesh and key metrics
- Visually engaging introduction to the platform

### Conversation Studio
- Rich chat interface located in `components/chat-panel.tsx`
- Follow-up suggestions for continued engagement
- Confidence disclosures for transparency
- Live status states for real-time feedback

### Architecture Storytelling
- Sections highlighting orchestrator steps
- Visualization of the agent spectrum
- Presentation of design pillars
- Clear communication of the system architecture

### Tailwind v4 Design System
- Custom OKLCH color palette
- Defined in `app/globals.css`
- Consistent and accessible design language

## Environment Setup

Create `client/.env.local` (or `.env`) with the backend + Supabase keys:

```env
NEXT_PUBLIC_API_BASE=http://localhost:8000
NEXT_PUBLIC_SUPABASE_URL=https://YOUR_PROJECT.supabase.co
NEXT_PUBLIC_SUPABASE_ANON_KEY=YOUR_SUPABASE_ANON_KEY
```

All three variables are required. Without Supabase keys, the app will throw during initialization.

## Development Workflow

### Starting Development Server
```bash
npm install
npm run dev
# bun dev / pnpm dev / yarn dev also work
```

Then visit [http://localhost:3000](http://localhost:3000).

### Backend Connectivity
Ensure the FastAPI server is running (see server README):

```bash
uv run python main.py
# or uvicorn main:app --reload --port 8000
```

The chat panel posts to `${NEXT_PUBLIC_API_BASE}/chat` with demo `user_id`/`session_id`. Update the payload as needed to integrate authentication.

## Project Structure

### Key Files and Components
- `app/page.tsx`: Landing page layout + sections
- `app/auth/page.tsx`: Supabase sign-in/sign-up portal
- `components/chat-panel.tsx`: Chat experience & API calls
- `components/forms/auth-form.tsx`: Shared email/password auth UI
- `components/providers/auth-provider.tsx`: Supabase session context
- `components/session/session-badge.tsx`: Header status + sign out
- `app/globals.css`: Tailwind theme variables and base styles
- `lib/utils.ts`: `cn` utility
- `lib/supabase-client.ts`: Browser Supabase client factory

## Component Details

### Chat Panel (`components/chat-panel.tsx`)
- Core chat interface component
- Handles API communication with the backend
- Manages conversation state
- Implements follow-up suggestion functionality
- Displays confidence levels for AI responses

### Auth Provider (`components/providers/auth-provider.tsx`)
- Manages Supabase session context
- Handles user authentication state
- Provides authentication services to child components

### Auth Form (`components/forms/auth-form.tsx`)
- Reusable authentication UI component
- Handles both sign-in and sign-up flows
- Integrates with Supabase authentication

## Styling System

### Global Styles (`app/globals.css`)
- Custom OKLCH color palette definition
- Base Tailwind CSS configurations
- Theme variables for consistent design
- Accessibility-focused color definitions

## Deployment

### Build Process
```bash
npm run build
npm run start
```

### Hosting Platforms
- Deploy on Vercel or any Node-friendly platform
- Set environment variables in the hosting environment:
  - `NEXT_PUBLIC_API_BASE`
  - `NEXT_PUBLIC_SUPABASE_URL`
  - `NEXT_PUBLIC_SUPABASE_ANON_KEY`

## Best Practices

### Environment Variables
- Never commit sensitive environment variables
- Use `.env.local` for local development
- Configure environment variables in deployment platforms securely

### Component Organization
- Follow Next.js App Router conventions
- Keep components modular and reusable
- Separate concerns between presentation and logic

### API Integration
- Use consistent API endpoints
- Handle errors gracefully
- Implement proper loading states
- Manage authentication tokens securely

## Troubleshooting

### Common Issues
1. Missing environment variables causing initialization errors
2. Backend connectivity issues when the server is not running
3. Supabase authentication problems

### Debugging Tips
- Check that the backend server is running on the expected port
- Verify all required environment variables are set
- Monitor browser console for client-side errors
- Use network tab to inspect API requests and responses