"use client";

import Link from "next/link";
import { useState } from "react";
import {
  ArrowUpRight,
  Bot,
  Loader2,
  Send,
  Sparkles,
  User,
} from "lucide-react";
import { cn } from "@/lib/utils";
import { useAuth } from "@/components/providers/auth-provider";

type ChatMessage = {
  role: "user" | "agent";
  content: string;
  intent?: string;
  agentName?: string;
  confidence?: number;
  suggestions?: string[] | null;
};

const API_BASE =
  process.env.NEXT_PUBLIC_API_BASE ?? "http://localhost:8000";

export function ChatPanel() {
  const { user, loading: authLoading } = useAuth();
  const [messages, setMessages] = useState<ChatMessage[]>([
    {
      role: "agent",
      content:
        "Hi! I'm the Intellara orchestrator. Ask about courses, certifications, or anything technical and I'll route you to the right specialist agent.",
    },
  ]);
  const [input, setInput] = useState("");
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const handleSend = async () => {
    const trimmed = input.trim();
    if (!trimmed || isLoading) return;

    if (!user) {
      setError("Please sign in to start a conversation with the agents.");
      return;
    }

    const userMessage: ChatMessage = { role: "user", content: trimmed };
    setMessages((prev) => [...prev, userMessage]);
    setInput("");
    setError(null);
    setIsLoading(true);

    try {
      const response = await fetch(`${API_BASE}/chat`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          message: trimmed,
          user_id: user.id,
          session_id: user.id,
        }),
      });

      if (!response.ok) {
        throw new Error(`Server responded with ${response.status}`);
      }

      const data = (await response.json()) as {
        message: string;
        intent: string;
        confidence: number;
        agent_used: string;
        suggestions?: string[] | null;
      };

      const agentMessage: ChatMessage = {
        role: "agent",
        content: data.message,
        intent: data.intent,
        agentName: data.agent_used,
        confidence: data.confidence,
        suggestions: data.suggestions ?? null,
      };

      setMessages((prev) => [...prev, agentMessage]);
    } catch (err) {
      console.error(err);
      setError(
        "We couldn't reach the agent API. Make sure the FastAPI server is running on the configured URL."
      );
      setMessages((prev) => [
        ...prev,
        {
          role: "agent",
          content:
            "I'm having trouble reaching the backend orchestrator. Please verify the server is running and try again.",
        },
      ]);
    } finally {
      setIsLoading(false);
    }
  };

  const handleKeyDown = (event: React.KeyboardEvent<HTMLTextAreaElement>) => {
    if (event.key === "Enter" && !event.shiftKey) {
      event.preventDefault();
      handleSend();
    }
  };

  const requiresAuth = !authLoading && !user;

  return (
    <div className="relative flex h-full flex-col overflow-hidden rounded-3xl border border-white/10 bg-white/5 p-6 text-white shadow-[0_40px_120px_rgba(15,23,42,0.45)] backdrop-blur">
      <div className="flex items-center justify-between pb-4">
        <div>
          <p className="text-sm uppercase tracking-[0.3em] text-slate-200">
            Live Agent Mesh
          </p>
          <h3 className="text-2xl font-semibold text-white">
            Conversation Studio
          </h3>
        </div>
        <span className="flex items-center gap-2 rounded-full border border-white/20 px-3 py-1 text-xs uppercase tracking-widest text-white/80">
          <Sparkles className="h-4 w-4 text-emerald-300" />
          Real-time
        </span>
      </div>

      {requiresAuth ? (
        <div className="flex flex-1 flex-col items-center justify-center rounded-2xl border border-white/10 bg-slate-950/60 text-center text-sm text-white/80">
          <p className="max-w-sm px-6 text-base text-white">
            Sign in to unlock the Conversation Studio and let the orchestrator
            route your requests through Intellara’s specialized agents.
          </p>
          <Link
            href="/auth"
            className="mt-4 inline-flex items-center gap-2 rounded-full border border-white/30 px-4 py-2 text-xs font-semibold uppercase tracking-[0.3em] text-white transition hover:border-emerald-300"
          >
            Launch Auth Portal
          </Link>
        </div>
      ) : (
        <div className="scrollbar-thin scrollbar-thumb-white/10 scrollbar-track-transparent flex-1 space-y-4 overflow-y-auto rounded-2xl bg-slate-900/40 p-4">
          {messages.map((message, index) => (
            <div
              key={`${message.role}-${index}-${message.intent ?? "none"}`}
              className={cn(
                "rounded-2xl border border-white/10 p-4 text-sm leading-relaxed shadow-inner",
                message.role === "user"
                  ? "ml-auto max-w-[85%] bg-white/10 text-white"
                  : "mr-auto max-w-full bg-slate-950/60 text-slate-100"
              )}
            >
              <div className="mb-2 flex items-center gap-2 text-xs uppercase tracking-[0.25em] text-white/60">
                {message.role === "user" ? (
                  <>
                    <User className="h-4 w-4 text-sky-300" />
                    You
                  </>
                ) : (
                  <>
                    <Bot className="h-4 w-4 text-emerald-200" />
                    {message.agentName ?? "Agent"}
                  </>
                )}
              </div>
              <p className="text-base">{message.content}</p>
              {message.intent && (
                <div className="mt-3 rounded-xl border border-white/10 bg-white/5 px-3 py-2 text-xs font-medium text-white/80">
                  <p className="flex items-center justify-between">
                    <span className="tracking-widest text-white/70">
                      Intent: {message.intent.replace(/_/g, " ")}
                    </span>
                    {typeof message.confidence === "number" && (
                      <span className="text-emerald-300">
                        {(message.confidence * 100).toFixed(0)}% confidence
                      </span>
                    )}
                  </p>
                </div>
              )}
              {message.suggestions?.length ? (
                <div className="mt-3">
                  <p className="mb-1 text-xs uppercase tracking-[0.25em] text-white/60">
                    Follow-ups
                  </p>
                  <div className="flex flex-wrap gap-2">
                    {message.suggestions.map((suggestion) => (
                      <button
                        key={suggestion}
                        onClick={() => setInput(suggestion)}
                        className="rounded-full border border-white/20 px-3 py-1 text-xs text-white/80 transition hover:border-white/60"
                      >
                        {suggestion}
                      </button>
                    ))}
                  </div>
                </div>
              ) : null}
            </div>
          ))}
          {isLoading && (
            <div className="flex items-center gap-3 text-sm text-white/70">
              <Loader2 className="h-4 w-4 animate-spin text-emerald-300" />
              Routing through specialized agents...
            </div>
          )}
        </div>
      )}

      {error && (
        <p className="mt-3 rounded-2xl border border-red-500/30 bg-red-500/10 px-4 py-2 text-sm text-red-200">
          {error}
        </p>
      )}

      <div className="mt-4 rounded-2xl border border-white/10 bg-slate-950/60 p-4">
        <textarea
          value={input}
          onChange={(event) => setInput(event.target.value)}
          onKeyDown={handleKeyDown}
          placeholder="Ask about free courses, certifications, or tools..."
          rows={3}
          disabled={requiresAuth}
          className="w-full resize-none rounded-2xl border border-white/10 bg-transparent p-3 text-sm text-white placeholder-white/50 focus:border-emerald-300/60 focus:outline-none disabled:cursor-not-allowed disabled:opacity-40"
        />
        {requiresAuth && (
          <p className="mt-2 text-xs text-white/60">
            Sign in to unlock direct access to Intellara’s multi-agent mesh.
          </p>
        )}
        <div className="mt-3 flex items-center justify-between">
          <div className="flex items-center gap-2 text-xs uppercase tracking-[0.3em] text-white/60">
            <ArrowUpRight className="h-4 w-4 text-emerald-300" />
            Press Enter to send
          </div>
          <button
            onClick={handleSend}
            disabled={isLoading || !user}
            className="flex items-center gap-2 rounded-full bg-emerald-400/90 px-4 py-2 text-sm font-semibold text-slate-950 transition hover:bg-emerald-300 disabled:cursor-not-allowed disabled:opacity-40"
          >
            {isLoading ? (
              <>
                <Loader2 className="h-4 w-4 animate-spin" />
                Routing
              </>
            ) : (
              <>
                Send
                <Send className="h-4 w-4" />
              </>
            )}
          </button>
        </div>
      </div>
    </div>
  );
}
