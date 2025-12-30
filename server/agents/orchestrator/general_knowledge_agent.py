import logging
from typing import Dict, Any, List, Optional
from datetime import datetime
import re

from services.llm_service import LLMService
from config.settings import settings

logger = logging.getLogger(__name__)


class GeneralKnowledgeAgent:
    """
    General Knowledge / FAQ Agent for the Intellara.org Agentic AI Chatbot.

    This agent handles general questions, frequently asked questions, and provides
    general information about Intellara.org, its mission, and related topics.
    It serves as a fallback for questions that don't clearly fit other agent categories.
    """

    def __init__(self):
        self.llm_service = LLMService()
        self.faq_database = self._initialize_faq_database()
        self.intellara_info = self._initialize_intellara_info()

    def _initialize_faq_database(self) -> List[Dict[str, str]]:
        """
        Initialize the FAQ database with common questions and answers.

        Returns:
            List of FAQ items
        """
        return [
            {
                "question": "What is Intellara.org?",
                "answer": "Intellara.org is a software & education organization that provides free education to students, converts paid courses into free access, provides online certificates, and launches free software products that solve real-world problems. Our mission is to democratize education & technology."
            },
            {
                "question": "How is Intellara.org funded?",
                "answer": "Intellara.org is funded through grants, donations, partnerships with educational institutions, and support from the open-source community. Our commitment to free education is supported by our belief that knowledge should be accessible to everyone."
            },
            {
                "question": "Are Intellara.org's courses really free?",
                "answer": "Yes, all of Intellara.org's courses and certifications are completely free. We believe in democratizing education and making quality learning accessible to everyone regardless of their financial situation."
            },
            {
                "question": "Who can access Intellara.org's resources?",
                "answer": "Anyone with an internet connection can access Intellara.org's resources. We welcome students, professionals, lifelong learners, and anyone seeking to expand their knowledge and skills."
            },
            {
                "question": "Do you offer certificates?",
                "answer": "Yes, we offer free certificates for course completion. Our certificates are verifiable and recognized as proof of your learning achievements."
            },
            {
                "question": "What types of courses do you offer?",
                "answer": "We offer courses in programming, web development, data science, digital literacy, and other technology-related fields. Our course catalog is continuously expanding to meet the needs of our learners."
            },
            {
                "question": "How can I contribute to Intellara.org?",
                "answer": "You can contribute by sharing our resources, volunteering as an instructor, providing feedback on courses, making donations, or spreading awareness about our mission to democratize education."
            },
            {
                "question": "Is there a mobile app for Intellara.org?",
                "answer": "Yes, we offer mobile applications for both iOS and Android that allow you to access courses, track your progress, and download content for offline learning."
            }
        ]

    def _initialize_intellara_info(self) -> Dict[str, Any]:
        """
        Initialize general information about Intellara.org.

        Returns:
            Dictionary containing Intellara information
        """
        return {
            "mission": "Democratizing education & technology for all students",
            "founded": "2023",
            "values": [
                "Accessibility",
                "Inclusivity",
                "Quality Education",
                "Innovation",
                "Community"
            ],
            "services": [
                "Free online courses",
                "Free certifications",
                "Educational resources",
                "Free software tools",
                "Career guidance"
            ],
            "impact": {
                "students_served": "100,000+",
                "courses_offered": 50,
                "certificates_issued": "50,000+",
                "countries_reached": 150
            }
        }

    async def handle_general_knowledge_query(self, query: str, context: Optional[Dict[str, Any]] = None) -> str:
        """
        Handle general knowledge and FAQ queries from users.

        Args:
            query: The user's general knowledge query
            context: Additional context information

        Returns:
            Response to the query
        """
        try:
            # Analyze the query to determine if it's a known FAQ or requires general knowledge
            analysis_prompt = self._create_general_knowledge_analysis_prompt(query, context)
            analysis_result = await self.llm_service.generate_response(analysis_prompt)

            # Generate appropriate response based on analysis
            response_prompt = self._create_general_knowledge_response_prompt(query, analysis_result, context)
            response = await self.llm_service.generate_response(response_prompt)

            # Add Intellara's mission and values
            final_response = self._enhance_with_intellara_values(response)

            logger.info(f"Handled general knowledge query: {query[:50]}...")
            return final_response

        except Exception as e:
            logger.error(f"Error in General Knowledge Agent: {str(e)}")
            return self._generate_fallback_response(query)

    def _create_general_knowledge_analysis_prompt(self, query: str, context: Optional[Dict[str, Any]]) -> str:
        """
        Create a prompt to analyze the general knowledge query.

        Args:
            query: The user's general knowledge query
            context: Additional context information

        Returns:
            Analysis prompt string
        """
        return f"""
        Analyze this general knowledge or FAQ query from a user:
        Query: "{query}"

        Context: {context or "No additional context provided"}

        Determine:
        1. Is this a frequently asked question that has a direct answer in our FAQ database?
        2. Does this question relate to Intellara.org's mission, services, or organization?
        3. What specific information is the user looking for?
        4. What tone should be used in the response (informative, welcoming, etc.)?

        Provide your analysis in a structured format.
        """

    def _create_general_knowledge_response_prompt(self, query: str, analysis: str, context: Optional[Dict[str, Any]]) -> str:
        """
        Create a prompt to generate general knowledge response.

        Args:
            query: The user's general knowledge query
            analysis: Analysis of the query
            context: Additional context information

        Returns:
            Response generation prompt string
        """
        return f"""
        Based on this general knowledge query and analysis, provide helpful information:

        Query: "{query}"
        Analysis: {analysis}

        Context: {context or "No additional context provided"}

        FAQ Database: {self.faq_database}
        Intellara Information: {self.intellara_info}

        Provide:
        1. Direct answer if this is a known FAQ
        2. Comprehensive information about Intellara.org if relevant
        3. Additional context that might be helpful
        4. Information about how to learn more or get involved
        5. Emphasis on Intellara's mission of democratizing education

        Format the response with:
        - Clear, direct answer to the question
        - Additional relevant information
        - Call to action if appropriate (explore courses, sign up, etc.)
        - Reaffirmation of our commitment to free education

        Keep the response informative, friendly, and aligned with Intellara's mission of democratizing education.
        """

    def _enhance_with_intellara_values(self, response: str) -> str:
        """
        Enhance the response with Intellara's mission and values.

        Args:
            response: The original response

        Returns:
            Enhanced response with Intellara values
        """
        enhanced = response

        # Add mission statement if not already included
        if "Intellara" not in response and "democratize" not in response and "free" not in response.lower():
            enhanced += "\n\nThis information reflects Intellara.org's commitment to democratizing education & technology for all students. All our resources and services are provided free of charge as part of our mission."

        return enhanced

    def _generate_fallback_response(self, query: str) -> str:
        """
        Generate a fallback response if the main process fails.

        Args:
            query: The user's general knowledge query

        Returns:
            Fallback response
        """
        return f"""
        Thank you for your question about: {query}

        Intellara.org is an organization dedicated to democratizing education & technology for all students. We provide:
        - Completely free online courses
        - Free certificates upon completion
        - Educational resources accessible to everyone
        - Free software products that solve real-world problems

        Our mission is to make quality education accessible regardless of financial circumstances.
        All of our courses, certifications, and tools are completely free to use.

        For more specific information, please ask a more detailed question or visit Intellara.org to explore our offerings.
        """

    async def search_faq(self, query: str) -> Optional[Dict[str, str]]:
        """
        Search the FAQ database for relevant questions.

        Args:
            query: The query to search for in FAQs

        Returns:
            Matching FAQ entry or None if not found
        """
        query_lower = query.lower()

        # First, try exact matches
        for faq in self.faq_database:
            if query_lower in faq["question"].lower():
                return faq

        # Then try partial matches in question or answer
        for faq in self.faq_database:
            if (query_lower in faq["question"].lower() or
                query_lower in faq["answer"].lower()):
                return faq

        # If no direct match, look for keywords
        for faq in self.faq_database:
            # Simple keyword matching
            question_words = faq["question"].lower().split()
            query_words = query_lower.split()
            common_words = set(question_words) & set(query_words)
            if len(common_words) >= 2:  # At least 2 common words
                return faq

        return None

    async def get_all_faqs(self) -> str:
        """
        Get all FAQs as a formatted string.

        Returns:
            Formatted string of all FAQs
        """
        faq_list = []
        for i, faq in enumerate(self.faq_database, 1):
            faq_list.append(f"{i}. {faq['question']}\n   {faq['answer']}")

        faq_str = "\n\n".join(faq_list)

        return f"""
        Here are all our Frequently Asked Questions:

        {faq_str}

        If you don't see your question here, feel free to ask me directly!
        """

    async def get_intellara_overview(self) -> str:
        """
        Get an overview of Intellara.org.

        Returns:
            Overview of Intellara.org
        """
        values_str = ", ".join(self.intellara_info["values"])
        services_str = ", ".join(self.intellara_info["services"])

        return f"""
        About Intellara.org:

        Mission: {self.intellara_info["mission"]}
        Founded: {self.intellara_info["founded"]}
        Core Values: {values_str}
        Services Offered: {services_str}

        Our Impact:
        • Students Served: {self.intellara_info["impact"]["students_served"]}
        • Courses Offered: {self.intellara_info["impact"]["courses_offered"]}
        • Certificates Issued: {self.intellara_info["impact"]["certificates_issued"]}
        • Countries Reached: {self.intellara_info["impact"]["countries_reached"]}

        Intellara.org is committed to democratizing education & technology for all students.
        We believe that quality education should be accessible to everyone, regardless of their financial situation.
        All our courses, certifications, and tools are completely free to use.
        """

    async def suggest_next_steps(self, user_profile: Optional[Dict[str, Any]] = None) -> str:
        """
        Suggest next steps for the user based on Intellara's offerings.

        Args:
            user_profile: Optional user profile information

        Returns:
            Suggested next steps
        """
        suggestions = [
            "Explore our free courses to begin your learning journey",
            "Create an account to track your progress and earn certificates",
            "Join our community to connect with other learners",
            "Try our free software tools designed to help with your studies",
            "Subscribe to our newsletter for updates on new courses and features"
        ]

        suggestions_str = "\n".join([f"• {suggestion}" for suggestion in suggestions])

        return f"""
        Here are some next steps you can take with Intellara.org:

        {suggestions_str}

        Remember, all our resources are completely free as part of our mission to democratize education.
        Start your learning journey today by exploring our course catalog!
        """


# Example usage
async def test_general_knowledge_agent():
    """
    Test function for the General Knowledge Agent.
    """
    agent = GeneralKnowledgeAgent()

    test_queries = [
        "What is Intellara.org?",
        "Are the courses really free?",
        "How many courses do you offer?",
        "Tell me about your mission"
    ]

    for query in test_queries:
        response = await agent.handle_general_knowledge_query(query)
        print(f"Query: {query}")
        print(f"Response: {response}")
        print("-" * 50)


if __name__ == "__main__":
    import asyncio
    asyncio.run(test_general_knowledge_agent())