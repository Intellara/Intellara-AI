import {
  Activity,
  ArrowRight,
  BookOpen,
  BrainCircuit,
  Compass,
  Cpu,
  GraduationCap,
  Layers,
  ShieldCheck,
} from "lucide-react";
import { ChatPanel } from "@/components/chat-panel";
import { SessionBadge } from "@/components/session/session-badge";

const missionHighlights = [
  {
    title: "Courses & Certifications",
    description:
      "Free, accredited learning paths curated for every student journey.",
    icon: GraduationCap,
  },
  {
    title: "Product Lab",
    description:
      "Launch-ready software that solves real problems for communities.",
    icon: Cpu,
  },
  {
    title: "Support Mesh",
    description:
      "Intent-aware agents that troubleshoot, recommend, and coach in real time.",
    icon: ShieldCheck,
  },
];

const orchestrationSteps = [
  {
    title: "Intent Analyzer",
    detail: "Classifies the request, extracts entities, and scores confidence.",
  },
  {
    title: "Agent Routing",
    detail:
      "Education, Certification, Product, Support, or General Knowledge specialists take over.",
  },
  {
    title: "Supabase Memory",
    detail:
      "Sessions, enrollments, and certifications persist so every chat has context.",
  },
  {
    title: "Insight Delivery",
    detail:
      "Responses are enriched with mission reminders, resources, and suggested follow-ups.",
  },
];

const metrics = [
  { label: "Students onboarded", value: "120K+" },
  { label: "Active free tools", value: "24" },
  { label: "Avg. response time", value: "1.7s" },
  { label: "Confidence threshold", value: "≥60%" },
];

const agentSpectrum = [
  {
    name: "Education Advisor",
    icon: BookOpen,
    focus: "Learning paths & study rituals",
  },
  {
    name: "Certification Desk",
    icon: Layers,
    focus: "Enrollment + verification",
  },
  {
    name: "Product Scout",
    icon: BrainCircuit,
    focus: "Free tool matchmaking",
  },
  {
    name: "Technical Support",
    icon: Activity,
    focus: "Troubleshooting & service health",
  },
];

export default function Home() {
  return (
    <div className="relative min-h-screen bg-slate-950 text-white">
      <div className="pointer-events-none absolute inset-0 bg-[radial-gradient(circle_at_top,_rgba(16,185,129,0.25),_transparent_50%),_radial-gradient(circle_at_20%_20%,_rgba(56,189,248,0.2),_transparent_40%)]" />
      <main className="relative mx-auto flex max-w-6xl flex-col gap-16 px-6 py-16 lg:gap-24 lg:py-24">
        <header className="flex flex-col items-start justify-between gap-4 sm:flex-row sm:items-center">
          <div>
            <p className="text-xs uppercase tracking-[0.4em] text-emerald-200">
              Intellara Access Status
            </p>
            <p className="text-sm text-white/70">
              Authenticate once to sync Supabase identity with every agent.
            </p>
          </div>
          <SessionBadge />
        </header>
        <section className="grid gap-10 rounded-[32px] border border-white/10 bg-slate-950/60 p-8 shadow-[0_60px_120px_rgba(2,6,23,0.65)] backdrop-blur lg:grid-cols-[1.05fr_0.95fr] lg:p-12">
          <div className="space-y-6">
            <span className="inline-flex items-center gap-2 rounded-full border border-white/20 px-4 py-1 text-xs uppercase tracking-[0.4em] text-emerald-200">
              <Compass className="h-4 w-4" />
              Intellara Mission Control
            </span>
            <h1 className="text-4xl font-semibold leading-tight tracking-tight text-white sm:text-5xl lg:text-6xl">
              Multi-agent intelligence built to{" "}
              <span className="text-emerald-300">democratize education</span>.
            </h1>
            <p className="max-w-xl text-lg text-slate-200">
              The Intellara.org Agentic AI Chatbot orchestrates intent analyzers,
              education advisors, certification desks, product scouts, and
              support engineers to deliver actionable, production-grade
              guidance—entirely free.
            </p>
            <div className="flex flex-wrap gap-3">
              <button className="group inline-flex items-center gap-3 rounded-full bg-white px-6 py-3 text-sm font-semibold text-slate-950 transition hover:bg-emerald-200">
                Launch the mesh
                <ArrowRight className="h-4 w-4 transition-transform group-hover:translate-x-1" />
              </button>
              <a
                href="https://intellara.org"
                className="inline-flex items-center gap-2 rounded-full border border-white/30 px-6 py-3 text-sm font-semibold text-white transition hover:border-white/70"
              >
                Explore roadmap
              </a>
            </div>
            <dl className="grid gap-4 rounded-3xl border border-white/10 bg-white/5 p-6 text-sm text-white/80 sm:grid-cols-2">
              {metrics.map((metric) => (
                <div key={metric.label}>
                  <dt className="text-xs uppercase tracking-[0.3em] text-white/60">
                    {metric.label}
                  </dt>
                  <dd className="text-2xl font-semibold text-white">
                    {metric.value}
                  </dd>
                </div>
              ))}
            </dl>
          </div>
          <ChatPanel />
        </section>

        <section className="grid gap-8 rounded-[32px] border border-white/10 bg-slate-900/40 p-10 backdrop-blur lg:grid-cols-2">
          <div className="space-y-4">
            <p className="text-xs uppercase tracking-[0.4em] text-slate-200">
              Mission pillars
            </p>
            <h2 className="text-3xl font-semibold text-white">
              A bold, student-first design language
            </h2>
            <p className="text-slate-200">
              Every workflow is tuned for clarity and courage: bold typography,
              atmospheric gradients, and motion cues that signal momentum.
              Education should feel premium, not perfunctory.
            </p>
          </div>
          <div className="grid gap-4 sm:grid-cols-2">
            {missionHighlights.map((item) => (
              <div
                key={item.title}
                className="rounded-3xl border border-white/10 bg-slate-950/60 p-5 shadow-lg shadow-emerald-500/10"
              >
                <item.icon className="h-10 w-10 text-emerald-300" />
                <h3 className="mt-4 text-lg font-semibold text-white">
                  {item.title}
                </h3>
                <p className="text-sm text-slate-300">{item.description}</p>
              </div>
            ))}
          </div>
        </section>

        <section className="rounded-[32px] border border-white/10 bg-gradient-to-br from-slate-950 via-slate-900 to-slate-900 p-10">
          <div className="flex flex-col gap-4">
            <p className="text-xs uppercase tracking-[0.4em] text-emerald-200">
              Orchestrator pipeline
            </p>
            <h2 className="text-3xl font-semibold text-white">
              How the mesh works
            </h2>
            <p className="max-w-2xl text-slate-200">
              Each request flows through deterministic guardrails before it hits
              a specialist agent. Confidence, context, and Supabase memory ensure
              continuity from one conversation to the next.
            </p>
          </div>
          <div className="mt-10 grid gap-4 md:grid-cols-2">
            {orchestrationSteps.map((step, index) => (
              <div
                key={step.title}
                className="relative rounded-3xl border border-white/10 bg-white/5 p-6"
              >
                <span className="absolute -top-3 left-6 inline-flex h-10 w-10 items-center justify-center rounded-2xl border border-white/20 bg-slate-950 text-sm font-semibold text-white">
                  {index + 1}
                </span>
                <h3 className="mt-6 text-xl font-semibold text-white">
                  {step.title}
                </h3>
                <p className="mt-2 text-sm text-slate-200">{step.detail}</p>
              </div>
            ))}
          </div>
        </section>

        <section className="rounded-[32px] border border-white/10 bg-slate-900/60 p-10">
          <div className="flex flex-wrap items-center justify-between gap-4">
            <div>
              <p className="text-xs uppercase tracking-[0.4em] text-slate-200">
                Agent spectrum
              </p>
              <h2 className="text-3xl font-semibold text-white">
                Specialists on call
              </h2>
            </div>
            <a
              href="https://intellara.org/agents"
              className="inline-flex items-center gap-2 rounded-full border border-white/30 px-4 py-2 text-xs font-semibold uppercase tracking-[0.3em] text-white transition hover:border-emerald-300"
            >
              View playbooks
              <ArrowRight className="h-4 w-4" />
            </a>
          </div>
          <div className="mt-8 grid gap-4 md:grid-cols-2">
            {agentSpectrum.map((agent) => (
              <div
                key={agent.name}
                className="flex flex-col gap-3 rounded-3xl border border-white/10 bg-slate-950/60 p-5"
              >
                <agent.icon className="h-10 w-10 text-emerald-300" />
                <h3 className="text-xl font-semibold text-white">
                  {agent.name}
                </h3>
                <p className="text-sm text-slate-300">{agent.focus}</p>
              </div>
            ))}
          </div>
        </section>

        <section className="mb-12 rounded-[32px] border border-white/10 bg-slate-950/70 p-8 text-sm text-slate-300">
          <div className="flex flex-col gap-6 lg:flex-row lg:items-center lg:justify-between">
            <div className="max-w-3xl space-y-2">
              <h3 className="text-lg font-semibold text-white">
                Connect the client & API
              </h3>
              <p>
                Start the FastAPI backend (
                <code>uv run python main.py</code>) and expose it over HTTP.
                Configure the frontend by setting{" "}
                <code className="rounded bg-white/10 px-2 py-1">
                  NEXT_PUBLIC_API_BASE
                </code>{" "}
                in <code>.env.local</code>. The chat panel automatically routes
                messages to <code>/chat</code>.
              </p>
            </div>
            <div className="rounded-3xl border border-white/10 bg-white/5 px-5 py-4 text-xs uppercase tracking-[0.4em] text-white/80">
              Built with Next.js 16 · Tailwind v4 · Lucide · Supabase-ready
            </div>
          </div>
        </section>
      </main>
    </div>
  );
}
