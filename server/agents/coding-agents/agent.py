import importlib.util
import logging
from pathlib import Path
import sys
from types import ModuleType
from typing import Any, Dict, List, Optional

CURRENT_DIR = Path(__file__).resolve()
SERVER_ROOT = CURRENT_DIR.parents[2]
if str(SERVER_ROOT) not in sys.path:
    sys.path.insert(0, str(SERVER_ROOT))

from services.llm_service import LLMService

_SKILLS_MODULE_NAME = "coding_agent_skills"
_SKILLS_PATH = Path(__file__).with_name("agent-skills").joinpath("skills.py")


def _load_skills_module() -> ModuleType:
    spec = importlib.util.spec_from_file_location(_SKILLS_MODULE_NAME, _SKILLS_PATH)
    if spec is None or spec.loader is None:
        raise ImportError(f"Unable to load coding agent skills module at {_SKILLS_PATH}")

    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


_skills_module = _load_skills_module()
CodingSkill = getattr(_skills_module, "CodingSkill")
find_relevant_skill = getattr(_skills_module, "find_relevant_skill")
get_all_skills = getattr(_skills_module, "get_all_skills")

logger = logging.getLogger(__name__)


class CodingAgent:
    """
    Coding-focused specialized agent.

    Responsibilities:
        * Detect the most relevant engineering skill (code gen, bug fixing, etc.)
        * Craft a structured prompt for the LLM with workflows & acceptance checks
        * Return a concise, actionable response for the user
    """

    def __init__(self):
        self.llm_service = LLMService()
        self.skills: List[CodingSkill] = get_all_skills()
        logger.info("Coding Agent initialized with %d skills", len(self.skills))

    def get_available_skills(self) -> List[CodingSkill]:
        """Expose skills for UI or orchestration layers."""
        return self.skills

    async def handle_coding_request(
        self,
        message: str,
        context: Optional[Dict[str, Any]] = None,
        max_tokens: int = 900,
    ) -> str:
        """
        Primary entry point used by the orchestrator.

        Args:
            message: Raw user prompt detailing the coding task.
            context: Optional metadata (files touched, stack, acceptance criteria).
            max_tokens: Override token budget for LLM responses.
        """
        context = context or {}
        skill = find_relevant_skill(message)

        prompt = self._build_prompt(message, context, skill)
        logger.debug(
            "CodingAgent routing request. skill=%s context_keys=%s",
            skill["id"] if skill else "none",
            list(context.keys()),
        )

        response = await self.llm_service.generate_response(
            prompt, max_tokens=max_tokens, temperature=0.35
        )

        if not response:
            return (
                "I attempted to fulfill your coding request but did not receive a valid "
                "response from the LLM. Please try again or provide additional details."
            )

        return response

    def _build_prompt(
        self,
        message: str,
        context: Dict[str, Any],
        skill: Optional[CodingSkill],
    ) -> str:
        """
        Assemble a structured system/user prompt that guides the LLM to follow
        our engineering workflow and Intellara mission.
        """
        mission = (
            "You are part of Intellara.org's agentic system whose mission is to "
            "democratize education and technology. Provide actionable, production-grade "
            "engineering help that junior developers can follow."
        )

        skill_section = (
            self._format_skill_section(skill)
            if skill
            else "No specific skill matched. Default to a balanced plan covering requirements, implementation, and validation."
        )

        context_section = self._format_context_section(context)

        return (
            f"{mission}\n\n"
            f"### Detected Skill Guidance\n{skill_section}\n\n"
            f"### User Request\n{message.strip()}\n\n"
            f"{context_section}\n"
            "### Response Expectations\n"
            "- Provide concise reasoning followed by the code or actions.\n"
            "- Reference files using relative paths.\n"
            "- End with explicit validation/testing steps.\n"
        )

    def _format_skill_section(self, skill: CodingSkill) -> str:
        workflow = "\n".join(f"  - {step}" for step in skill.get("workflow", []))
        quality = "\n".join(f"  - {check}" for check in skill.get("quality_checks", []))
        output = "\n".join(f"  - {item}" for item in skill.get("output_format", []))

        return (
            f"Skill: {skill['name']} ({skill['id']})\n"
            f"Focus: {skill.get('focus', 'N/A')}\n"
            f"Description: {skill.get('description', 'N/A')}\n"
            f"Workflow:\n{workflow or '  - Follow best engineering practices.'}\n"
            f"Quality Checks:\n{quality or '  - Ensure correctness and safety.'}\n"
            f"Output Format:\n{output or '  - Summary and next steps.'}"
        )

    def _format_context_section(self, context: Dict[str, Any]) -> str:
        if not context:
            return "### Context\n- No additional context supplied."

        lines = ["### Context"]
        for key, value in context.items():
            lines.append(f"- {key}: {value}")
        return "\n".join(lines)
