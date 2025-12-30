## Intellara Agentic Frontend

The client application showcases Intellara.org’s mission-centric UI and a fully interactive “Conversation Studio” chat surface that connects to the FastAPI multi-agent backend.

### Features

- **Mission hero:** Animated gradient hero explaining the agent mesh and key metrics.
- **Conversation Studio:** Rich chat interface (`components/chat-panel.tsx`) with follow-up suggestions, confidence disclosures, and live status states.
- **Architecture storytelling:** Sections that highlight orchestrator steps, agent spectrum, and design pillars.
- **Tailwind v4 design system:** Custom OKLCH palette defined in `app/globals.css`.

### Environment Setup

Create `client/.env.local` (or `.env`) with the backend + Supabase keys:

```env
NEXT_PUBLIC_API_BASE=http://localhost:8000
NEXT_PUBLIC_SUPABASE_URL=https://YOUR_PROJECT.supabase.co
NEXT_PUBLIC_SUPABASE_ANON_KEY=YOUR_SUPABASE_ANON_KEY
```

All three variables are required. Without Supabase keys the app will throw during initialization.

### Development

```bash
npm install
npm run dev
# bun dev / pnpm dev / yarn dev also work
```

Then visit [http://localhost:3000](http://localhost:3000).

### Backend Connectivity

Ensure the FastAPI server is running (see `/server` README):

```bash
uv run python main.py
# or uvicorn main:app --reload --port 8000
```

The chat panel posts to `${NEXT_PUBLIC_API_BASE}/chat` with demo `user_id`/`session_id`. Update the payload as needed to integrate authentication.

### Project Structure

- `app/page.tsx`: Landing page layout + sections.
- `app/auth/page.tsx`: Supabase sign-in/sign-up portal.
- `components/chat-panel.tsx`: Chat experience & API calls.
- `components/forms/auth-form.tsx`: Shared email/password auth UI.
- `components/providers/auth-provider.tsx`: Supabase session context.
- `components/session/session-badge.tsx`: Header status + sign out.
- `app/globals.css`: Tailwind theme variables and base styles.
- `lib/utils.ts`: `cn` utility.
- `lib/supabase-client.ts`: Browser Supabase client factory.

### Deployment

Build and serve like any Next.js app:

```bash
npm run build
npm run start
```

Deploy on Vercel or any Node-friendly platform. Remember to set `NEXT_PUBLIC_API_BASE`, `NEXT_PUBLIC_SUPABASE_URL`, and `NEXT_PUBLIC_SUPABASE_ANON_KEY` in the hosting environment.
