"use client";

import { useState } from "react";
import Link from "next/link";
import { Loader2, Lock, Mail, Sparkles } from "lucide-react";
import { supabase } from "@/lib/supabase-client";
import { cn } from "@/lib/utils";

type Mode = "sign-in" | "sign-up";

export function AuthForm({ initialMode = "sign-in" }: { initialMode?: Mode }) {
  const [mode, setMode] = useState<Mode>(initialMode);
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [confirmPassword, setConfirmPassword] = useState("");
  const [loading, setLoading] = useState(false);
  const [message, setMessage] = useState<string | null>(null);
  const [error, setError] = useState<string | null>(null);

  const handleSubmit = async (event: React.FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    setLoading(true);
    setMessage(null);
    setError(null);

    try {
      if (mode === "sign-up" && password !== confirmPassword) {
        throw new Error("Passwords do not match.");
      }

      if (mode === "sign-in") {
        const { error } = await supabase.auth.signInWithPassword({
          email,
          password,
        });
        if (error) {
          throw error;
        }
        setMessage("You're signed in. Redirecting back to the studio...");
      } else {
        const { error } = await supabase.auth.signUp({
          email,
          password,
          options: {
            emailRedirectTo: `${window.location.origin}/auth`,
          },
        });
        if (error) {
          throw error;
        }
        setMessage("Check your inbox to confirm your account.");
      }
    } catch (err) {
      setError(
        err instanceof Error ? err.message : "Something went wrong. Try again."
      );
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="rounded-[28px] border border-white/10 bg-slate-950/70 p-8 text-white shadow-[0_45px_90px_rgba(2,6,23,0.65)]">
      <div className="flex items-center gap-3 text-xs uppercase tracking-[0.4em] text-white/60">
        <Sparkles className="h-4 w-4 text-emerald-300" />
        Intellara Credentials
      </div>
      <h1 className="mt-4 text-3xl font-semibold tracking-tight text-white">
        {mode === "sign-in"
          ? "Welcome back to the mesh"
          : "Create your mission profile"}
      </h1>
      <p className="mt-2 text-sm text-white/70">
        Use the email/password combo configured in Supabase Auth. Accounts are
        free forever.
      </p>

      <form onSubmit={handleSubmit} className="mt-8 space-y-4">
        <label className="flex flex-col gap-2 text-sm text-white/80">
          Email
          <div className="relative">
            <Mail className="absolute left-3 top-1/2 h-4 w-4 -translate-y-1/2 text-white/40" />
            <input
              type="email"
              required
              value={email}
              onChange={(event) => setEmail(event.target.value)}
              className="w-full rounded-2xl border border-white/10 bg-white/5 px-10 py-3 text-white placeholder:text-white/40 focus:border-emerald-300/70 focus:outline-none"
              placeholder="you@intellara.org"
            />
          </div>
        </label>

        <label className="flex flex-col gap-2 text-sm text-white/80">
          Password
          <div className="relative">
            <Lock className="absolute left-3 top-1/2 h-4 w-4 -translate-y-1/2 text-white/40" />
            <input
              type="password"
              required
              value={password}
              onChange={(event) => setPassword(event.target.value)}
              className="w-full rounded-2xl border border-white/10 bg-white/5 px-10 py-3 text-white placeholder:text-white/40 focus:border-emerald-300/70 focus:outline-none"
              placeholder="••••••••"
            />
          </div>
        </label>

        {mode === "sign-up" && (
          <label className="flex flex-col gap-2 text-sm text-white/80">
            Confirm Password
            <input
              type="password"
              required
              value={confirmPassword}
              onChange={(event) => setConfirmPassword(event.target.value)}
              className="w-full rounded-2xl border border-white/10 bg-white/5 px-4 py-3 text-white placeholder:text-white/40 focus:border-emerald-300/70 focus:outline-none"
              placeholder="Repeat password"
            />
          </label>
        )}

        {error && (
          <p className="rounded-2xl border border-red-500/40 bg-red-500/10 px-4 py-3 text-sm text-red-100">
            {error}
          </p>
        )}
        {message && (
          <p className="rounded-2xl border border-emerald-400/30 bg-emerald-400/10 px-4 py-3 text-sm text-emerald-50">
            {message}
          </p>
        )}

        <button
          type="submit"
          disabled={loading}
          className={cn(
            "flex w-full items-center justify-center gap-2 rounded-full bg-white px-6 py-3 text-sm font-semibold text-slate-950 transition hover:bg-emerald-200",
            loading && "cursor-wait opacity-70"
          )}
        >
          {loading ? (
            <>
              <Loader2 className="h-4 w-4 animate-spin" />
              Processing
            </>
          ) : mode === "sign-in" ? (
            "Sign in securely"
          ) : (
            "Create account"
          )}
        </button>
      </form>

      <p className="mt-6 text-center text-sm text-white/70">
        {mode === "sign-in" ? "Need an account?" : "Already have an account?"}{" "}
        <button
          type="button"
          onClick={() => {
            setMode(mode === "sign-in" ? "sign-up" : "sign-in");
            setMessage(null);
            setError(null);
          }}
          className="font-semibold text-emerald-300 underline-offset-4 hover:underline"
        >
          Switch to {mode === "sign-in" ? "sign up" : "sign in"}
        </button>
      </p>

      <p className="mt-4 text-center text-xs uppercase tracking-[0.4em] text-white/50">
        <Link href="/">← Back to mission control</Link>
      </p>
    </div>
  );
}
