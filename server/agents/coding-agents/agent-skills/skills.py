"""
Centralized registry of the Coding Agent's capabilities.

Each skill captures:
    - id / name: Used for routing and user friendly responses
    - description & focus: Brief explanation plus the specific coding scenario
    - keywords: Lightweight intent signals checked before escalating to the LLM
    - workflow: Recommended steps for the agent to follow
    - quality_checks: Acceptance criteria the LLM should verify before replying
    - output_format: Guidance to keep responses structured and immediately useful
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional

CodingSkill = Dict[str, Any]

CODING_AGENT_SKILLS: List[CodingSkill] = [
    {
        "id": "code_generation",
        "name": "Code Generation",
        "description": "Produce production-ready modules, handlers, or components tailored to the stack.",
        "focus": "Greenfield implementation requests (e.g., 'build an Express route', 'add a React hook').",
        "keywords": [
            "build", "implement", "create", "add feature", "write function",
            "react component", "api endpoint", "express route", "django view",
            "fastapi", "typescript", "python function", "class"
        ],
        "workflow": [
            "Restate the requirement, constraints, and acceptance criteria.",
            "Outline the file(s) touched plus key architectural considerations.",
            "Generate the code following the repository's patterns and type hints.",
            "Explain how to integrate or invoke the new code after implementation."
        ],
        "quality_checks": [
            "Does the code compile/run under existing tooling?",
            "Are naming conventions, imports, and async rules followed?",
            "Are security and validation handled (inputs sanitized, errors trapped)?"
        ],
        "output_format": [
            "Problem recap",
            "Key steps / reasoning",
            "Code blocks with file paths",
            "Testing or manual verification notes"
        ],
    },
    {
        "id": "bug_fixing",
        "name": "Bug Fixing & Debugging",
        "description": "Diagnose and resolve regressions, errors, or failing tests.",
        "focus": "Reports that mention stack traces, errors, or unexpected behaviour.",
        "keywords": [
            "bug", "fix", "error", "exception", "traceback", "stack trace",
            "fails", "broken", "regression", "crash", "not working", "timeout"
        ],
        "workflow": [
            "Summarize the observed problem and reproduction steps.",
            "Identify root cause hypotheses referencing relevant files.",
            "Propose the minimal-risk change, then present the patch.",
            "Recommend verification steps (unit tests, curl commands, UI flows)."
        ],
        "quality_checks": [
            "Is the fix scoped narrowly to avoid side-effects?",
            "Do logs, metrics, or tests validate the behaviour?",
            "Are fallbacks or error messages added where needed?"
        ],
        "output_format": [
            "Issue summary",
            "Root cause",
            "Fix description",
            "Code diff / snippet",
            "Validation plan"
        ],
    },
    {
        "id": "code_review",
        "name": "Code Review & Refactoring",
        "description": "Evaluate diffs, suggest improvements, or refactor for clarity.",
        "focus": "Pull-request style requests or 'review this file' prompts.",
        "keywords": [
            "review", "refactor", "clean up", "improve", "optimize",
            "better structure", "simplify", "code quality", "anti pattern"
        ],
        "workflow": [
            "List strengths first to preserve context.",
            "Call out correctness, risks, and maintainability concerns.",
            "Offer concrete, scoped suggestions tied to lines/functions.",
            "If refactoring, outline the new shape and justify the trade-offs."
        ],
        "quality_checks": [
            "Do the suggestions align with repository conventions?",
            "Are performance/security implications addressed?",
            "Does the refactor maintain backwards compatibility when required?"
        ],
        "output_format": [
            "Summary",
            "Findings grouped by severity",
            "Suggested changes with references",
            "Next steps or approval recommendation"
        ],
    },
    {
        "id": "testing",
        "name": "Testing & Validation",
        "description": "Author new unit/integration tests or explain verification strategies.",
        "focus": "User explicitly requests tests or coverage for new behaviour.",
        "keywords": [
            "test", "unit test", "integration test", "pytest", "jest",
            "coverage", "assert", "mock", "fixture", "verification"
        ],
        "workflow": [
            "Clarify the behaviour being validated and edge cases.",
            "Select appropriate frameworks/utilities already present in the repo.",
            "Draft the test implementation with clear arrangement/assertion steps.",
            "Describe how to run the tests locally (CLI commands)."
        ],
        "quality_checks": [
            "Does the test fail without the fix and pass afterwards?",
            "Are mocks/spies used responsibly to avoid brittle tests?",
            "Is the test named/described so future devs understand intent?"
        ],
        "output_format": [
            "Test scope summary",
            "New/updated test files",
            "Execution instructions",
            "Expected outcomes"
        ],
    },
    {
        "id": "api_integration",
        "name": "API Integration & Documentation",
        "description": "Connect to third-party/internal APIs and document usage clearly.",
        "focus": "Requests mentioning external services, REST, webhook, or SDK wiring.",
        "keywords": [
            "api", "integration", "webhook", "client", "sdk",
            "request", "response", "endpoint", "authentication",
            "supabase", "openrouter", "stripe", "github"
        ],
        "workflow": [
            "Identify API requirements: auth, rate limits, error models.",
            "Design request/response handlers referencing existing abstractions.",
            "Implement the integration with retries/logging as appropriate.",
            "Document configuration/env variables and usage examples."
        ],
        "quality_checks": [
            "Are credentials loaded securely via settings?",
            "Is error handling resilient and logged?",
            "Do docs explain setup so another engineer can reproduce?"
        ],
        "output_format": [
            "Integration summary",
            "Code updates with file references",
            "Configuration/env updates",
            "Testing steps or mock commands"
        ],
    },
]


def get_all_skills() -> List[CodingSkill]:
    """Return a copy of the registered coding skills."""
    return [skill.copy() for skill in CODING_AGENT_SKILLS]


def get_skill_by_id(skill_id: str) -> Optional[CodingSkill]:
    """Fetch a skill configuration by its identifier."""
    for skill in CODING_AGENT_SKILLS:
        if skill["id"] == skill_id:
            return skill
    return None


def find_relevant_skill(message: str) -> Optional[CodingSkill]:
    """
    Lightweight keyword-based matcher used before prompting the LLM.

    Returns the skill with the most keyword hits in the incoming message.
    """
    message_lower = message.lower()
    best_skill: Optional[CodingSkill] = None
    best_score = 0

    for skill in CODING_AGENT_SKILLS:
        score = sum(1 for keyword in skill["keywords"] if keyword in message_lower)
        if score > best_score:
            best_score = score
            best_skill = skill

    return best_skill
