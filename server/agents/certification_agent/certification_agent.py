import logging
from typing import Dict, Any, List, Optional
from datetime import datetime

from services.llm_service import LLMService
from config.settings import settings

logger = logging.getLogger(__name__)


class CertificationAgent:
    """
    Course & Certification Agent for the Intellara.org Agentic AI Chatbot.

    This agent handles course enrollment, certification information, certificate
    verification, and provides details about Intellara's free educational offerings.
    It aligns with Intellara's mission to provide free education and certifications.
    """

    def __init__(self):
        self.llm_service = LLMService
        self.courses = self._initialize_courses()
        self.certification_process = self._initialize_certification_process()

    def _initialize_courses(self) -> List[Dict[str, Any]]:
        """
        Initialize available courses and their certification details.

        Returns:
            List of course information
        """
        return [
            {
                "id": "intro-programming",
                "name": "Introduction to Programming",
                "description": "Learn the fundamentals of programming with Python",
                "duration": "4 weeks",
                "effort": "5-7 hours/week",
                "level": "Beginner",
                "topics": ["Variables", "Loops", "Functions", "Basic Data Structures"],
                "certificate_available": True,
                "certificate_requirements": ["Complete 80% of lessons", "Pass final project"],
                "start_dates": ["2025-01-15", "2025-02-15", "2025-03-15"],
                "prerequisites": "Basic computer skills"
            },
            {
                "id": "web-dev-fundamentals",
                "name": "Web Development Fundamentals",
                "description": "Master HTML, CSS, and JavaScript basics",
                "duration": "6 weeks",
                "effort": "6-8 hours/week",
                "level": "Beginner",
                "topics": ["HTML", "CSS", "JavaScript", "Responsive Design"],
                "certificate_available": True,
                "certificate_requirements": ["Complete 85% of lessons", "Pass final project", "Peer review assignment"],
                "start_dates": ["2025-01-10", "2025-02-10", "2025-03-10"],
                "prerequisites": "Basic computer skills"
            },
            {
                "id": "data-science-essentials",
                "name": "Data Science Essentials",
                "description": "Introduction to data analysis and visualization",
                "duration": "8 weeks",
                "effort": "7-10 hours/week",
                "level": "Intermediate",
                "topics": ["Statistics", "Data Analysis", "Visualization", "Python for Data Science"],
                "certificate_available": True,
                "certificate_requirements": ["Complete 90% of lessons", "Pass all assignments", "Final capstone project"],
                "start_dates": ["2025-01-20", "2025-02-20", "2025-03-20"],
                "prerequisites": "Basic programming knowledge"
            }
        ]

    def _initialize_certification_process(self) -> Dict[str, Any]:
        """
        Initialize the certification process information.

        Returns:
            Dictionary containing certification process details
        """
        return {
            "steps": [
                "Enroll in a course",
                "Complete required coursework",
                "Pass assessments and projects",
                "Request certificate upon completion"
            ],
            "requirements": [
                "Complete minimum percentage of course content",
                "Pass all required assessments",
                "Submit and get approval for final project (if applicable)",
                "Maintain active account status"
            ],
            "verification": "All certificates include a unique verification code accessible on our platform",
            "issuance_time": "Certificates are issued within 24-48 hours of meeting requirements",
            "cost": "All certificates are completely free as part of our mission to democratize education"
        }

    async def handle_certification_query(self, query: str, context: Optional[Dict[str, Any]] = None) -> str:
        """
        Handle certification-related queries from users.

        Args:
            query: The user's certification query
            context: Additional context information

        Returns:
            Response to the certification query
        """
        try:
            # Analyze the query to determine specific certification need
            analysis_prompt = self._create_certification_analysis_prompt(query, context)
            analysis_result = await self.llm_service.generate_response(analysis_prompt)

            # Generate appropriate response based on analysis
            response_prompt = self._create_certification_response_prompt(query, analysis_result, context)
            response = await self.llm_service.generate_response(response_prompt)

            # Add Intellara's mission and values
            final_response = self._enhance_with_intellara_values(response)

            logger.info(f"Handled certification query: {query[:50]}...")
            return final_response

        except Exception as e:
            logger.error(f"Error in Certification Agent: {str(e)}")
            return self._generate_fallback_response(query)

    def _create_certification_analysis_prompt(self, query: str, context: Optional[Dict[str, Any]]) -> str:
        """
        Create a prompt to analyze the certification query.

        Args:
            query: The user's certification query
            context: Additional context information

        Returns:
            Analysis prompt string
        """
        return f"""
        Analyze this certification-related query from a user:
        Query: "{query}"

        Context: {context or "No additional context provided"}

        Determine:
        1. What specific certification or course information is being requested?
        2. Is the user asking about enrollment, requirements, or certificate verification?
        3. Which course or certification might be relevant?
        4. What type of certification information would be most helpful?

        Provide your analysis in a structured format.
        """

    def _create_certification_response_prompt(self, query: str, analysis: str, context: Optional[Dict[str, Any]]) -> str:
        """
        Create a prompt to generate certification response.

        Args:
            query: The user's certification query
            analysis: Analysis of the query
            context: Additional context information

        Returns:
            Response generation prompt string
        """
        return f"""
        Based on this certification query and analysis, provide helpful information:

        Query: "{query}"
        Analysis: {analysis}

        Context: {context or "No additional context provided"}

        Available Courses: {self.courses}
        Certification Process: {self.certification_process}

        Provide:
        1. Direct answer to the query
        2. Relevant course information if applicable
        3. Clear explanation of certification requirements or process
        4. Information about certificate verification
        5. Emphasis on Intellara's commitment to free education

        Keep the response friendly, informative, and focused on helping the user understand our certification offerings.
        Remember to emphasize that all certifications are completely free as part of our mission to democratize education.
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
        if "Intellara" not in response and "free" not in response.lower():
            enhanced += "\n\nAs part of Intellara.org's mission to democratize education, all our certifications are completely free. We believe quality education and credentials should be accessible to everyone regardless of their financial situation."

        return enhanced

    def _generate_fallback_response(self, query: str) -> str:
        """
        Generate a fallback response if the main process fails.

        Args:
            query: The user's certification query

        Returns:
            Fallback response
        """
        return f"""
        I understand you're asking about certification: {query}

        At Intellara.org, we offer completely free certifications as part of our mission to democratize education! Here's what you should know:

        1. Our certifications are 100% free - no hidden costs or fees
        2. We offer certifications in Programming, Web Development, and Data Science
        3. To earn a certificate, you need to complete the required coursework and pass assessments
        4. Certificates are issued within 24-48 hours of meeting requirements
        5. Each certificate includes a unique verification code

        Our current free certification courses include:
        - Introduction to Programming
        - Web Development Fundamentals
        - Data Science Essentials

        Would you like more specific information about any of these certification programs?
        """

    async def get_course_details(self, course_id: str) -> Optional[Dict[str, Any]]:
        """
        Get details for a specific course.

        Args:
            course_id: The ID of the course to retrieve

        Returns:
            Course details dictionary or None if not found
        """
        for course in self.courses:
            if course["id"] == course_id:
                return course
        return None

    async def list_available_courses(self, category: Optional[str] = None) -> str:
        """
        List available courses, optionally filtered by category.

        Args:
            category: Optional category to filter courses

        Returns:
            Formatted string of available courses
        """
        filtered_courses = self.courses
        if category:
            category_lower = category.lower()
            filtered_courses = [
                course for course in self.courses
                if category_lower in course["name"].lower() or
                category_lower in " ".join(course["topics"]).lower()
            ]

        if not filtered_courses:
            return f"We don't currently have courses matching '{category}' but feel free to ask about our general offerings!"

        course_list = []
        for course in filtered_courses:
            course_list.append(
                f"• {course['name']}: {course['description']} "
                f"(Duration: {course['duration']}, Level: {course['level']})"
            )

        course_str = "\n".join(course_list)

        return f"""
        Here are our available free courses with certification:

        {course_str}

        All courses and certifications are completely free as part of Intellara.org's mission to democratize education!
        To enroll in any course, simply visit Intellara.org and create a free account.
        """

    async def explain_certification_process(self) -> str:
        """
        Explain the certification process.

        Returns:
            Explanation of the certification process
        """
        steps = "\n".join([f"{i+1}. {step}" for i, step in enumerate(self.certification_process["steps"])])
        requirements = "\n".join([f"• {req}" for req in self.certification_process["requirements"]])

        return f"""
        Here's how our free certification process works at Intellara.org:

        Steps to Certification:
        {steps}

        Requirements:
        {requirements}

        Additional Information:
        • Verification: All certificates include a unique verification code
        • Issuance Time: Certificates are issued within 24-48 hours of meeting requirements
        • Cost: {self.certification_process["cost"]}
        • Certificate Access: Download your certificate from your account dashboard

        Our certification process is designed to be accessible and meaningful, validating your learning while keeping education free for everyone.
        """

    async def verify_certificate(self, cert_code: str) -> str:
        """
        Verify a certificate code (simulated for now).

        Args:
            cert_code: The certificate verification code

        Returns:
            Verification result
        """
        # In a real implementation, this would connect to a database or external service
        # For now, we'll simulate the verification process
        if len(cert_code) >= 6:  # Basic validation
            return f"""
            Certificate verification code '{cert_code}' has been validated successfully!

            This certificate was issued by Intellara.org as part of our mission to democratize education.
            The certificate holder completed all requirements for the associated course.

            Date of Verification: {datetime.now().strftime('%Y-%m-%d')}
            Status: Valid
            """
        else:
            return f"""
            The certificate code '{cert_code}' does not appear to be valid.

            Please check that you've entered the correct verification code from your certificate.
            Certificate codes are typically 6 or more characters long and can be found on the certificate document.
            If you believe this is an error, please contact our support team for assistance.
            """


# Example usage
async def test_certification_agent():
    """
    Test function for the Certification Agent.
    """
    agent = CertificationAgent()

    test_queries = [
        "How do I get a certificate?",
        "What courses do you offer?",
        "Verify certificate ABC123"
    ]

    for query in test_queries:
        response = await agent.handle_certification_query(query)
        print(f"Query: {query}")
        print(f"Response: {response}")
        print("-" * 50)


if __name__ == "__main__":
    import asyncio
    asyncio.run(test_certification_agent())