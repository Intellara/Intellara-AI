import logging
from typing import Dict, Any, List, Optional
from enum import Enum

from schemas.chat import IntentClassification

logger = logging.getLogger(__name__)


class IntentType(Enum):
    EDUCATION_ADVISORY = "education_advisory"
    COURSE_CERTIFICATION = "course_certification"
    PRODUCT_RECOMMENDATION = "product_recommendation"
    TECHNICAL_SUPPORT = "technical_support"
    GENERAL_KNOWLEDGE = "general_knowledge"
    OTHER = "other"


class IntentAnalyzerAgent:
    """
    Intent Analyzer Agent for the Intellara.org Agentic AI Chatbot.

    This agent analyzes user input to determine the intent and select the appropriate
    specialized agent to handle the request. It uses pattern matching and keyword
    analysis to classify intents with confidence scores.
    """

    def __init__(self):
        # Define intent patterns and keywords
        self.intent_patterns = {
            IntentType.EDUCATION_ADVISORY: {
                "keywords": [
                    "education", "learn", "study", "course", "subject", "topic", "tutorial",
                    "study plan", "academic", "educational", "school", "university", "college",
                    "student", "learning", "curriculum", "syllabus", "exam", "test", "grade",
                    "assignment", "homework", "research", "study guide", "education path"
                ],
                "confidence_boosters": [
                    "free education", "how to learn", "best way to study", "study tips",
                    "education advice", "learning resources", "academic guidance"
                ]
            },
            IntentType.COURSE_CERTIFICATION: {
                "keywords": [
                    "certificate", "certification", "course", "enroll", "register", "sign up",
                    "online course", "free course", "course access", "certificate program",
                    "credential", "certify", "certified", "course completion", "certificate",
                    "accreditation", "course material", "syllabus", "course structure",
                    "course duration", "certificate verification", "course certificate"
                ],
                "confidence_boosters": [
                    "free certificate", "get certified", "certificate course", "certification program",
                    "free course with certificate", "verify certificate", "issue certificate"
                ]
            },
            IntentType.PRODUCT_RECOMMENDATION: {
                "keywords": [
                    "product", "software", "tool", "app", "application", "recommend",
                    "suggest", "best", "top", "free", "software product", "tech tool",
                    "product recommendation", "tool recommendation", "software recommendation",
                    "free software", "open source", "solution", "app recommendation",
                    "product suggestion", "software suggestion", "tool suggestion"
                ],
                "confidence_boosters": [
                    "free software", "free tool", "best free", "recommended tool",
                    "free product", "open source alternative", "free solution"
                ]
            },
            IntentType.TECHNICAL_SUPPORT: {
                "keywords": [
                    "help", "support", "issue", "problem", "bug", "error", "fix",
                    "troubleshoot", "technical", "support", "problem", "solution",
                    "debug", "error message", "technical issue", "support ticket",
                    "troubleshooting", "technical support", "bug report", "error fix",
                    "system issue", "platform issue", "account issue", "login issue"
                ],
                "confidence_boosters": [
                    "technical support", "need help", "having issues", "error occurred",
                    "can't access", "not working", "trouble with", "help with"
                ]
            },
            IntentType.GENERAL_KNOWLEDGE: {
                "keywords": [
                    "what", "how", "why", "when", "where", "who", "question", "ask",
                    "information", "know", "tell me", "explain", "about", "what is",
                    "define", "meaning", "definition", "information", "details",
                    "fact", "knowledge", "query", "inquiry", "general", "common",
                    "frequently asked", "faq", "common question", "basic question"
                ],
                "confidence_boosters": [
                    "faq", "frequently asked", "common question", "general question",
                    "tell me about", "what is", "how does", "explain", "define"
                ]
            }
        }

        # Map intents to agent names
        self.agent_mapping = {
            IntentType.EDUCATION_ADVISORY: "EducationAdvisorAgent",
            IntentType.COURSE_CERTIFICATION: "CertificationAgent",
            IntentType.PRODUCT_RECOMMENDATION: "ProductRecommendationAgent",
            IntentType.TECHNICAL_SUPPORT: "TechnicalSupportAgent",
            IntentType.GENERAL_KNOWLEDGE: "GeneralKnowledgeAgent",
            IntentType.OTHER: "GeneralKnowledgeAgent"
        }

    async def analyze_intent(self, message: str) -> IntentClassification:
        """
        Analyze the user's message to determine intent and confidence level.

        Args:
            message: The user's input message

        Returns:
            IntentClassification object with intent type, confidence, and selected agent
        """
        message_lower = message.lower().strip()

        # Calculate scores for each intent type
        intent_scores = {}
        for intent_type, patterns in self.intent_patterns.items():
            score = self._calculate_intent_score(message_lower, patterns)
            intent_scores[intent_type] = score

        # Find the highest scoring intent
        best_intent = max(intent_scores, key=intent_scores.get)
        best_score = intent_scores[best_intent]

        # Calculate confidence (0.0 to 1.0)
        total_score = sum(intent_scores.values())
        confidence = best_score / total_score if total_score > 0 else 0.0

        # Cap confidence to realistic range
        confidence = min(confidence, 1.0)

        # Determine secondary intents
        secondary_intents = []
        for intent_type, score in intent_scores.items():
            if intent_type != best_intent and score > 0:
                secondary_intents.append(intent_type.value)

        # Prepare entities if any are found
        entities = self._extract_entities(message_lower)

        return IntentClassification(
            primary_intent=best_intent.value,
            confidence=confidence,
            selected_agent=self.agent_mapping[best_intent],
            secondary_intents=secondary_intents if secondary_intents else None,
            entities=entities if entities else None
        )

    def _calculate_intent_score(self, message: str, patterns: Dict[str, List[str]]) -> float:
        """
        Calculate a score for how well the message matches the intent patterns.

        Args:
            message: The user's message (lowercase)
            patterns: Dictionary containing keywords and confidence boosters

        Returns:
            Score representing how well the message matches the intent
        """
        score = 0.0

        # Score based on regular keywords
        for keyword in patterns["keywords"]:
            if keyword in message:
                score += 1.0

        # Boost score for confidence boosters
        for booster in patterns["confidence_boosters"]:
            if booster in message:
                score += 2.0  # Higher weight for confidence boosters

        return score

    def _extract_entities(self, message: str) -> Optional[Dict[str, Any]]:
        """
        Extract entities from the message (basic implementation).

        Args:
            message: The user's message (lowercase)

        Returns:
            Dictionary of extracted entities or None if none found
        """
        entities = {}

        # Simple entity extraction patterns
        if "free" in message:
            entities["cost"] = "free"

        if any(word in message for word in ["course", "courses", "learning"]):
            entities["category"] = "education"

        if any(word in message for word in ["certificate", "certification", "certified"]):
            entities["category"] = "certification"

        if any(word in message for word in ["product", "software", "tool", "app"]):
            entities["category"] = "product"

        if any(word in message for word in ["help", "support", "issue", "problem"]):
            entities["category"] = "support"

        return entities if entities else None


# Example usage
async def test_intent_analyzer():
    """
    Test function for the Intent Analyzer Agent.
    """
    analyzer = IntentAnalyzerAgent()

    test_messages = [
        "I want to learn about machine learning",
        "How can I get a free certificate?",
        "Recommend a free software tool",
        "I'm having issues with the platform",
        "What is Intellara.org?",
        "Tell me about free education options"
    ]

    for message in test_messages:
        result = await analyzer.analyze_intent(message)
        print(f"Message: '{message}' -> Intent: {result.primary_intent}, Confidence: {result.confidence:.2f}")


if __name__ == "__main__":
    import asyncio
    asyncio.run(test_intent_analyzer())