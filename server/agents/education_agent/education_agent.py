import logging
from typing import Dict, Any, List, Optional
from datetime import datetime

from services.llm_service import LLMService
from config.settings import settings

logger = logging.getLogger(__name__)


class EducationAdvisorAgent:
    """
    Education Advisor Agent for the Intellara.org Agentic AI Chatbot.

    This agent provides educational advice, study guidance, course recommendations,
    and learning path suggestions. It focuses on helping students with their
    educational journey, aligning with Intellara's mission to democratize education.
    """

    def __init__(self):
        self.llm_service = LLMService()
        self.education_resources = self._initialize_education_resources()

    def _initialize_education_resources(self) -> Dict[str, Any]:
        """
        Initialize education resources and information.

        Returns:
            Dictionary containing education resources and information
        """
        return {
            "free_courses": [
                {
                    "name": "Introduction to Programming",
                    "description": "Learn the basics of programming with Python",
                    "level": "beginner",
                    "duration": "4 weeks",
                    "prerequisites": "None"
                },
                {
                    "name": "Web Development Fundamentals",
                    "description": "HTML, CSS, and JavaScript basics",
                    "level": "beginner",
                    "duration": "6 weeks",
                    "prerequisites": "Basic computer skills"
                },
                {
                    "name": "Data Science Essentials",
                    "description": "Introduction to data analysis and visualization",
                    "level": "intermediate",
                    "duration": "8 weeks",
                    "prerequisites": "Basic programming knowledge"
                }
            ],
            "study_tips": [
                "Set specific, achievable goals for each study session",
                "Use the Pomodoro Technique: study for 25 minutes, then take a 5-minute break",
                "Create a consistent study schedule and stick to it",
                "Take notes by hand when possible - it improves retention",
                "Teach what you've learned to someone else to reinforce understanding",
                "Use spaced repetition for memorization",
                "Stay hydrated and take care of your physical health while studying"
            ],
            "learning_paths": {
                "programming": [
                    "Learn basic programming concepts",
                    "Choose a programming language (Python, JavaScript, etc.)",
                    "Build small projects",
                    "Learn version control (Git)",
                    "Explore frameworks and libraries",
                    "Build more complex projects",
                    "Contribute to open source projects"
                ],
                "web_development": [
                    "HTML & CSS fundamentals",
                    "JavaScript basics",
                    "Responsive design principles",
                    "Frontend frameworks (React, Vue, etc.)",
                    "Backend development (Node.js, Python, etc.)",
                    "Database fundamentals",
                    "Deployment and hosting"
                ],
                "data_science": [
                    "Statistics and mathematics fundamentals",
                    "Programming with Python or R",
                    "Data manipulation and analysis",
                    "Data visualization",
                    "Machine learning basics",
                    "Deep learning concepts",
                    "Specialized domain knowledge"
                ]
            }
        }

    async def provide_education_advice(self, query: str, context: Optional[Dict[str, Any]] = None) -> str:
        """
        Provide educational advice based on the user's query.

        Args:
            query: The user's educational query
            context: Additional context information

        Returns:
            Educational advice response
        """
        try:
            # Analyze the query to determine the specific educational need
            analysis_prompt = self._create_education_analysis_prompt(query, context)
            analysis_result = await self.llm_service.generate_response(analysis_prompt)

            # Generate personalized education advice
            advice_prompt = self._create_education_advice_prompt(query, analysis_result, context)
            advice_response = await self.llm_service.generate_response(advice_prompt)

            # Add Intellara's mission and values to the response
            final_response = self._enhance_with_intellara_values(advice_response)

            logger.info(f"Provided education advice for query: {query[:50]}...")
            return final_response

        except Exception as e:
            logger.error(f"Error in Education Advisor Agent: {str(e)}")
            return self._generate_fallback_response(query)

    def _create_education_analysis_prompt(self, query: str, context: Optional[Dict[str, Any]]) -> str:
        """
        Create a prompt to analyze the educational query.

        Args:
            query: The user's educational query
            context: Additional context information

        Returns:
            Analysis prompt string
        """
        return f"""
        Analyze this educational query from a student seeking help:
        Query: "{query}"

        Context: {context or "No additional context provided"}

        Determine:
        1. What specific educational topic or need is being addressed?
        2. What level of expertise does the user seem to have?
        3. What type of educational advice would be most helpful?
        4. Are there any specific constraints or requirements mentioned?

        Provide your analysis in a structured format.
        """

    def _create_education_advice_prompt(self, query: str, analysis: str, context: Optional[Dict[str, Any]]) -> str:
        """
        Create a prompt to generate educational advice.

        Args:
            query: The user's educational query
            analysis: Analysis of the query
            context: Additional context information

        Returns:
            Advice generation prompt string
        """
        return f"""
        Based on this educational query and analysis, provide personalized education advice:

        Query: "{query}"
        Analysis: {analysis}

        Context: {context or "No additional context provided"}

        Intellara.org Resources:
        - Free courses: {self.education_resources['free_courses']}
        - Study tips: {self.education_resources['study_tips']}
        - Learning paths: {list(self.education_resources['learning_paths'].keys())}

        Provide:
        1. Direct answer to the query
        2. Relevant free resources from Intellara.org
        3. Personalized study tips if applicable
        4. Learning path suggestions if applicable
        5. Encouragement aligned with Intellara's mission of democratizing education

        Keep the response friendly, encouraging, and focused on helping the student succeed.
        Make sure to emphasize that these are free educational resources available to everyone.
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
        if "Intellara" not in response and "democratize" not in response:
            enhanced += "\n\nRemember, Intellara.org is committed to democratizing education and technology for all students. All our resources and courses are completely free to access and use."

        return enhanced

    def _generate_fallback_response(self, query: str) -> str:
        """
        Generate a fallback response if the main process fails.

        Args:
            query: The user's educational query

        Returns:
            Fallback response
        """
        return f"""
        I understand you're looking for educational advice about: {query}

        As part of Intellara.org's mission to democratize education, I recommend exploring our free educational resources:

        1. Check out our free courses including:
           - Introduction to Programming
           - Web Development Fundamentals
           - Data Science Essentials

        2. Try these effective study tips:
           - Set specific goals for each study session
           - Use the Pomodoro Technique for focused learning
           - Practice regularly and build projects to reinforce learning

        3. Consider following structured learning paths in programming, web development, or data science.

        Would you like me to provide more specific information about any of these resources or learning paths?
        """

    async def suggest_learning_path(self, subject: str, level: str = "beginner") -> str:
        """
        Suggest a learning path for a specific subject and level.

        Args:
            subject: The subject for which to suggest a learning path
            level: The user's experience level (beginner, intermediate, advanced)

        Returns:
            Learning path suggestion
        """
        subject_lower = subject.lower()

        # Map common subject variations to our learning paths
        subject_mapping = {
            "programming": "programming",
            "coding": "programming",
            "web development": "web_development",
            "web dev": "web_development",
            "data science": "data_science",
            "data": "data_science",
            "machine learning": "data_science",
            "ml": "data_science"
        }

        mapped_subject = None
        for key, value in subject_mapping.items():
            if key in subject_lower:
                mapped_subject = value
                break

        if not mapped_subject or mapped_subject not in self.education_resources['learning_paths']:
            return f"I can help you with learning paths for programming, web development, or data science. For other subjects, please let me know more details about what you'd like to learn!"

        learning_path = self.education_resources['learning_paths'][mapped_subject]

        # Adjust for level if needed
        if level.lower() != "beginner":
            # For intermediate/advanced users, suggest skipping basic steps
            adjusted_path = learning_path
        else:
            adjusted_path = learning_path

        path_steps = "\n".join([f"{i+1}. {step}" for i, step in enumerate(adjusted_path)])

        return f"""
        Here's a recommended learning path for {subject} at the {level} level:

        {path_steps}

        Remember, learning is a journey! Start with the basics and gradually progress to more advanced topics. All of Intellara.org's resources are free to help you on this educational journey.
        """

    async def recommend_free_courses(self, subject: Optional[str] = None) -> str:
        """
        Recommend free courses based on subject or overall.

        Args:
            subject: Optional subject to filter courses

        Returns:
            Course recommendations
        """
        courses = self.education_resources['free_courses']

        if subject:
            subject_lower = subject.lower()
            filtered_courses = [
                course for course in courses
                if subject_lower in course['name'].lower() or subject_lower in course['description'].lower()
            ]
            if not filtered_courses:
                return f"I don't have specific courses for '{subject}' at the moment, but I can recommend our general free courses."
            courses = filtered_courses

        course_list = []
        for course in courses:
            course_list.append(
                f"- {course['name']}: {course['description']} "
                f"(Level: {course['level']}, Duration: {course['duration']})"
            )

        course_str = "\n".join(course_list)

        return f"""
        Intellara.org offers these free courses to help democratize education:

        {course_str}

        All courses are completely free to access. To enroll, simply visit Intellara.org and create an account. Our mission is to make quality education accessible to everyone!
        """


# Example usage
async def test_education_agent():
    """
    Test function for the Education Advisor Agent.
    """
    agent = EducationAdvisorAgent()

    test_queries = [
        "I want to learn programming but don't know where to start",
        "What are good study tips?",
        "Recommend free courses for web development"
    ]

    for query in test_queries:
        response = await agent.provide_education_advice(query)
        print(f"Query: {query}")
        print(f"Response: {response}")
        print("-" * 50)


if __name__ == "__main__":
    import asyncio
    asyncio.run(test_education_agent())