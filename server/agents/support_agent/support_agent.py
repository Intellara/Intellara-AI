import logging
from typing import Dict, Any, List, Optional
from datetime import datetime
import re

from services.llm_service import LLMService
from config.settings import settings

logger = logging.getLogger(__name__)


class TechnicalSupportAgent:
    """
    Technical Support Agent for the Intellara.org Agentic AI Chatbot.

    This agent handles technical issues, troubleshooting, and provides support
    for Intellara's platform and services. It focuses on helping users resolve
    technical problems efficiently while maintaining Intellara's supportive tone.
    """

    def __init__(self):
        self.llm_service = LLMService()
        self.known_issues = self._initialize_known_issues()
        self.troubleshooting_guides = self._initialize_troubleshooting_guides()
        self.faq = self._initialize_faq()

    def _initialize_known_issues(self) -> List[Dict[str, Any]]:
        """
        Initialize known issues and their status.

        Returns:
            List of known issues
        """
        return [
            {
                "id": "login-issues",
                "title": "Login Issues",
                "description": "Some users experiencing difficulties logging in",
                "status": "Investigating",
                "affected_features": ["Account login", "Dashboard access"],
                "workaround": "Try clearing browser cache and cookies, then restart your browser",
                "last_updated": "2025-01-10T10:00:00Z"
            },
            {
                "id": "mobile-app-sync",
                "title": "Mobile App Sync Delay",
                "description": "Minor delays in data synchronization between web and mobile apps",
                "status": "Resolved",
                "affected_features": ["Mobile app", "Data sync"],
                "resolution": "Updated mobile app to version 1.2.3 resolves this issue",
                "last_updated": "2025-01-08T14:30:00Z"
            }
        ]

    def _initialize_troubleshooting_guides(self) -> Dict[str, List[str]]:
        """
        Initialize troubleshooting guides for common issues.

        Returns:
            Dictionary mapping issue types to troubleshooting steps
        """
        return {
            "login": [
                "Clear your browser cache and cookies",
                "Try logging in with an incognito/private window",
                "Check that your caps lock is off for password entry",
                "Verify your email address is correct",
                "Reset your password if needed",
                "Check if your account is verified"
            ],
            "performance": [
                "Refresh the page (Ctrl+F5 or Cmd+Shift+R)",
                "Check your internet connection speed",
                "Close other browser tabs/applications to free up resources",
                "Try using a different browser",
                "Clear your browser's cache and cookies"
            ],
            "account": [
                "Verify your email address is correct",
                "Check your spam/junk folder for verification emails",
                "Try resetting your password",
                "Ensure you're using the correct email for your account",
                "Contact support if account recovery options don't work"
            ],
            "mobile_app": [
                "Update to the latest version of the app",
                "Force close and reopen the app",
                "Check your device's storage space",
                "Restart your device",
                "Reinstall the app if issues persist"
            ]
        }

    def _initialize_faq(self) -> List[Dict[str, str]]:
        """
        Initialize frequently asked questions.

        Returns:
            List of FAQ items
        """
        return [
            {
                "question": "How do I reset my password?",
                "answer": "Go to the login page and click 'Forgot Password'. Enter your email address and follow the instructions sent to your inbox."
            },
            {
                "question": "How do I update my email address?",
                "answer": "Log into your account, go to Settings > Account Information, and update your email address. You'll need to verify the new email."
            },
            {
                "question": "Why can't I access my certificates?",
                "answer": "Make sure you've completed all requirements for the course. Certificates are available in your account dashboard under 'My Certificates' after completion."
            },
            {
                "question": "How do I contact support directly?",
                "answer": "You can contact our support team by emailing support@intellara.org or using this chat interface."
            }
        ]

    async def handle_support_request(self, query: str, context: Optional[Dict[str, Any]] = None) -> str:
        """
        Handle technical support requests from users.

        Args:
            query: The user's support query
            context: Additional context information

        Returns:
            Support response
        """
        try:
            # Analyze the query to determine the type of support needed
            analysis_prompt = self._create_support_analysis_prompt(query, context)
            analysis_result = await self.llm_service.generate_response(analysis_prompt)

            # Generate appropriate support response
            response_prompt = self._create_support_response_prompt(query, analysis_result, context)
            response = await self.llm_service.generate_response(response_prompt)

            # Add Intellara's supportive tone
            final_response = self._enhance_with_intellara_support_tone(response)

            logger.info(f"Handled support request: {query[:50]}...")
            return final_response

        except Exception as e:
            logger.error(f"Error in Technical Support Agent: {str(e)}")
            return self._generate_fallback_response(query)

    def _create_support_analysis_prompt(self, query: str, context: Optional[Dict[str, Any]]) -> str:
        """
        Create a prompt to analyze the support query.

        Args:
            query: The user's support query
            context: Additional context information

        Returns:
            Analysis prompt string
        """
        return f"""
        Analyze this technical support query from a user:
        Query: "{query}"

        Context: {context or "No additional context provided"}

        Determine:
        1. What specific technical issue is the user experiencing?
        2. What category does this issue fall into (login, performance, account, mobile app, etc.)?
        3. How urgent is this issue?
        4. Are there any known issues that might relate to this query?
        5. What troubleshooting steps might be appropriate?

        Provide your analysis in a structured format.
        """

    def _create_support_response_prompt(self, query: str, analysis: str, context: Optional[Dict[str, Any]]) -> str:
        """
        Create a prompt to generate support response.

        Args:
            query: The user's support query
            analysis: Analysis of the query
            context: Additional context information

        Returns:
            Response generation prompt string
        """
        return f"""
        Based on this support query and analysis, provide helpful technical support:

        Query: "{query}"
        Analysis: {analysis}

        Context: {context or "No additional context provided"}

        Known Issues: {self.known_issues}
        Troubleshooting Guides: {self.troubleshooting_guides}
        FAQ: {self.faq}

        Provide:
        1. Acknowledgment of the user's issue with empathy
        2. Direct solution if known, or relevant troubleshooting steps
        3. Information about any known related issues
        4. Alternative solutions if the primary solution doesn't work
        5. Clear next steps for the user
        6. Information about how to get further help if needed

        Format the response with:
        - Empathetic acknowledgment
        - Clear solution or troubleshooting steps (numbered list)
        - Any relevant known issues
        - Next steps if the solution doesn't work
        - Contact information for further assistance

        Keep the response supportive, clear, and focused on helping the user resolve their issue quickly.
        Maintain Intellara's friendly and helpful tone.
        """

    def _enhance_with_intellara_support_tone(self, response: str) -> str:
        """
        Enhance the response with Intellara's supportive tone.

        Args:
            response: The original response

        Returns:
            Enhanced response with Intellara support tone
        """
        enhanced = response

        # Add supportive closing if not already included
        if "support" not in response.lower() or "contact" not in response.lower():
            enhanced += "\n\nWe're here to help you succeed with our free educational resources. If you continue to experience issues, please reach out to our support team at support@intellara.org."

        return enhanced

    def _generate_fallback_response(self, query: str) -> str:
        """
        Generate a fallback response if the main process fails.

        Args:
            query: The user's support query

        Returns:
            Fallback response
        """
        return f"""
        I understand you're experiencing an issue: {query}

        I apologize for any inconvenience this may be causing. Here's how I can help:

        1. First, try these general troubleshooting steps:
           - Refresh the page (Ctrl+F5 or Cmd+Shift+R)
           - Clear your browser cache and cookies
           - Try accessing the platform from a different browser
           - Restart your device if needed

        2. Check our Frequently Asked Questions for common issues:
           - How to reset your password
           - How to update your email address
           - Accessing your certificates
           - Contacting support directly

        3. If these steps don't resolve your issue, please contact our support team directly at support@intellara.org with details about the problem you're experiencing.

        We're committed to providing the best possible experience with our free educational resources. Thank you for your patience as we work to resolve any issues.
        """

    async def get_troubleshooting_steps(self, issue_type: str) -> str:
        """
        Get troubleshooting steps for a specific issue type.

        Args:
            issue_type: The type of issue (login, performance, account, etc.)

        Returns:
            Troubleshooting steps
        """
        issue_type_lower = issue_type.lower()

        # Map common terms to our known issue types
        type_mapping = {
            "login": "login",
            "sign in": "login",
            "sign in": "login",
            "performance": "performance",
            "slow": "performance",
            "slow loading": "performance",
            "account": "account",
            "profile": "account",
            "email": "account",
            "mobile": "mobile_app",
            "app": "mobile_app",
            "mobile app": "mobile_app"
        }

        mapped_type = None
        for key, value in type_mapping.items():
            if key in issue_type_lower:
                mapped_type = value
                break

        if not mapped_type or mapped_type not in self.troubleshooting_guides:
            return "I can provide troubleshooting steps for login issues, performance problems, account issues, and mobile app issues. Please specify the type of issue you're experiencing."

        steps = self.troubleshooting_guides[mapped_type]
        steps_formatted = "\n".join([f"{i+1}. {step}" for i, step in enumerate(steps)])

        return f"""
        Here are the troubleshooting steps for {mapped_type.replace('_', ' ')} issues:

        {steps_formatted}

        Try these steps in order, and let me know if the issue persists. If these steps don't resolve your problem, please provide more details about what's happening.
        """

    async def check_known_issues(self) -> str:
        """
        Check and report on known issues.

        Returns:
            Report on known issues
        """
        active_issues = [issue for issue in self.known_issues if issue["status"] != "Resolved"]

        if not active_issues:
            return "There are currently no known issues affecting the platform. Everything is running smoothly!"

        issue_list = []
        for issue in active_issues:
            issue_list.append(
                f"• {issue['title']}: {issue['description']} "
                f"(Status: {issue['status']})"
            )

        issue_str = "\n".join(issue_list)

        return f"""
        Here are the current known issues affecting the platform:

        {issue_str}

        For issues marked as 'Investigating', our team is actively working on a resolution.
        Check back for updates or subscribe to our status page for notifications about fixes.
        """

    async def get_faq_answer(self, question_topic: str) -> Optional[str]:
        """
        Get answer to a frequently asked question based on topic.

        Args:
            question_topic: Topic to search FAQ for

        Returns:
            FAQ answer or None if not found
        """
        topic_lower = question_topic.lower()

        for item in self.faq:
            if (topic_lower in item["question"].lower() or
                topic_lower in item["answer"].lower()):
                return f"Q: {item['question']}\nA: {item['answer']}"

        return None

    async def escalate_to_human_support(self, issue_summary: str) -> str:
        """
        Generate information for escalating to human support.

        Args:
            issue_summary: Summary of the issue to escalate

        Returns:
            Escalation information
        """
        return f"""
        I understand this issue requires more specialized attention. I'll help you connect with our human support team.

        Issue Summary: {issue_summary}

        To get direct human support:

        1. Email: support@intellara.org
           - Include detailed information about the issue
           - Screenshots if applicable
           - Steps you've already tried to resolve the issue

        2. Priority Support Ticket:
           - Visit: https://intellara.org/support-ticket
           - Select the appropriate category for your issue
           - Provide detailed information in the description field

        3. Expected Response Time: Within 24 hours for standard tickets, within 4 hours for urgent issues

        Our support team will review your case and provide personalized assistance. Thank you for your patience.
        """


# Example usage
async def test_support_agent():
    """
    Test function for the Technical Support Agent.
    """
    agent = TechnicalSupportAgent()

    test_queries = [
        "I can't log in to my account",
        "The website is running slow",
        "How do I reset my password?",
        "My mobile app isn't syncing"
    ]

    for query in test_queries:
        response = await agent.handle_support_request(query)
        print(f"Query: {query}")
        print(f"Response: {response}")
        print("-" * 50)


if __name__ == "__main__":
    import asyncio
    asyncio.run(test_support_agent())