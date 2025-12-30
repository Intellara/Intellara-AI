"use client";

import { AuthForm } from "@/components/forms/auth-form";
import Link from "next/link";

export default function AuthPage() {
  return (
    <div className="relative min-h-screen bg-slate-950 text-white">
      <div className="pointer-events-none absolute inset-0 bg-[radial-gradient(circle_at_top,_rgba(16,185,129,0.25),_transparent_50%),_radial-gradient(circle_at_20%_20%,_rgba(56,189,248,0.2),_transparent_40%)]" />
      <main className="relative mx-auto flex min-h-screen max-w-5xl flex-col justify-center px-6 py-16 lg:flex-row lg:items-center lg:gap-16">
        <section className="mb-12 space-y-6 lg:w-1/2 lg:mb-0">
          <p className="text-xs uppercase tracking-[0.4em] text-emerald-200">
            Intellara Access Portal
          </p>
          <h1 className="text-4xl font-semibold leading-tight text-white lg:text-5xl">
            Authenticate once. Access every{" "}
            <span className="text-emerald-300">agentic service</span>.
          </h1>
          <p className="text-lg text-white/80">
            Signing in links your Supabase identity with education advisors,
            certification desks, product scouts, and support specialists.
            Sessions persist securely in Supabase with automatic refresh.
          </p>
          <div className="rounded-3xl border border-white/10 bg-white/5 p-6 text-sm text-white/80">
            <p className="text-xs uppercase tracking-[0.4em] text-white/60">
              Supabase Auth Highlights
            </p>
            <ul className="mt-3 list-disc space-y-1 pl-5">
              <li>Email/password with confirmation links</li>
              <li>JWT tokens auto-refreshed in the browser</li>
              <li>Session-aware chat responses & Supabase logging</li>
            </ul>
            <Link
              href="/"
              className="mt-4 inline-flex items-center gap-2 text-sm font-semibold text-emerald-300"
            >
              ← Return to conversation studio
            </Link>
          </div>
        </section>

        <section className="lg:w-1/2">
          <AuthForm />
        </section>
      </main>
    </div>
  );
}
