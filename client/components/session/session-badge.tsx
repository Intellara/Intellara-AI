"use client";

import Link from "next/link";
import { LogOut, ShieldCheck, UserRound } from "lucide-react";
import { useAuth } from "@/components/providers/auth-provider";

export function SessionBadge() {
  const { user, loading, signOut } = useAuth();

  if (loading) {
    return (
      <div className="inline-flex items-center gap-2 rounded-full border border-white/20 bg-white/5 px-4 py-2 text-xs uppercase tracking-[0.35em] text-white/60">
        <ShieldCheck className="h-4 w-4 text-emerald-300" />
        Checking session…
      </div>
    );
  }

  if (!user) {
    return (
      <Link
        href="/auth"
        className="inline-flex items-center gap-2 rounded-full border border-white/30 px-4 py-2 text-xs font-semibold uppercase tracking-[0.3em] text-white transition hover:border-emerald-300"
      >
        <UserRound className="h-4 w-4 text-emerald-300" />
        Sign in
      </Link>
    );
  }

  return (
    <div className="flex items-center gap-3 rounded-full border border-white/20 bg-white/5 px-4 py-2 text-xs uppercase tracking-[0.3em] text-white/80">
      <span className="flex items-center gap-2">
        <UserRound className="h-4 w-4 text-emerald-300" />
        {user.email}
      </span>
      <button
        onClick={signOut}
        className="inline-flex items-center gap-1 rounded-full border border-white/30 px-2 py-1 text-[11px] font-semibold uppercase tracking-[0.3em] text-white/80 transition hover:border-red-300 hover:text-red-200"
      >
        <LogOut className="h-3 w-3" />
        Log out
      </button>
    </div>
  );
}
