import logging
from typing import Dict, Any, List, Optional
from datetime import datetime

from services.llm_service import LLMService
from config.settings import settings

logger = logging.getLogger(__name__)


class ProductRecommendationAgent:
    """
    Product Recommendation Agent for the Intellara.org Agentic AI Chatbot.

    This agent recommends free software products, tools, and applications that
    solve real-world problems. It aligns with Intellara's mission to launch free
    software products that help students and the community.
    """

    def __init__(self):
        self.llm_service = LLMService()
        self.products = self._initialize_products()
        self.use_cases = self._initialize_use_cases()

    def _initialize_products(self) -> List[Dict[str, Any]]:
        """
        Initialize available free products and tools.

        Returns:
            List of product information
        """
        return [
            {
                "id": "study-planner",
                "name": "Intellara Study Planner",
                "description": "A comprehensive study planning and tracking application",
                "category": "Education",
                "platform": ["Web", "Mobile"],
                "features": [
                    "Personalized study schedules",
                    "Progress tracking",
                    "Goal setting",
                    "Reminder notifications",
                    "Performance analytics"
                ],
                "target_users": ["Students", "Lifelong learners", "Professionals"],
                "problem_solved": "Helps students create effective study plans and track their progress",
                "free": True,
                "url": "https://intellara.org/study-planner"
            },
            {
                "id": "code-collab",
                "name": "Intellara Code Collaborator",
                "description": "Real-time collaborative coding environment for students",
                "category": "Development",
                "platform": ["Web"],
                "features": [
                    "Real-time collaborative coding",
                    "Version control integration",
                    "Code review tools",
                    "Learning paths",
                    "Peer feedback system"
                ],
                "target_users": ["Programming students", "Developers", "Educators"],
                "problem_solved": "Enables students to collaborate on coding projects in real-time",
                "free": True,
                "url": "https://intellara.org/code-collab"
            },
            {
                "id": "note-organizer",
                "name": "Intellara Note Organizer",
                "description": "Smart note-taking and organization tool with AI-powered insights",
                "category": "Productivity",
                "platform": ["Web", "Mobile"],
                "features": [
                    "AI-powered organization",
                    "Searchable notes",
                    "Cross-platform sync",
                    "Collaboration features",
                    "Export options"
                ],
                "target_users": ["Students", "Researchers", "Writers"],
                "problem_solved": "Helps students organize and find their notes efficiently",
                "free": True,
                "url": "https://intellara.org/note-organizer"
            },
            {
                "id": "career-path",
                "name": "Intellara Career Path Finder",
                "description": "AI-powered career guidance and skill development platform",
                "category": "Career",
                "platform": ["Web"],
                "features": [
                    "Career path recommendations",
                    "Skill gap analysis",
                    "Learning resource suggestions",
                    "Progress tracking",
                    "Industry insights"
                ],
                "target_users": ["Students", "Job seekers", "Career changers"],
                "problem_solved": "Guides students in choosing and pursuing suitable career paths",
                "free": True,
                "url": "https://intellara.org/career-path"
            }
        ]

    def _initialize_use_cases(self) -> Dict[str, List[str]]:
        """
        Initialize common use cases for product recommendations.

        Returns:
            Dictionary mapping categories to common use cases
        """
        return {
            "education": [
                "organizing study materials",
                "planning study schedules",
                "collaborating on projects",
                "taking notes",
                "tracking learning progress"
            ],
            "development": [
                "collaborative coding",
                "version control",
                "code review",
                "project management",
                "learning programming"
            ],
            "productivity": [
                "organizing tasks",
                "managing notes",
                "time management",
                "document collaboration",
                "information management"
            ],
            "career": [
                "career exploration",
                "skill development",
                "job searching",
                "portfolio building",
                "networking"
            ]
        }

    async def recommend_products(self, query: str, context: Optional[Dict[str, Any]] = None) -> str:
        """
        Recommend products based on the user's query and needs.

        Args:
            query: The user's product-related query
            context: Additional context information

        Returns:
            Product recommendations
        """
        try:
            # Analyze the query to determine product needs
            analysis_prompt = self._create_product_analysis_prompt(query, context)
            analysis_result = await self.llm_service.generate_response(analysis_prompt)

            # Generate appropriate product recommendations
            response_prompt = self._create_product_recommendation_prompt(query, analysis_result, context)
            response = await self.llm_service.generate_response(response_prompt)

            # Add Intellara's mission and values
            final_response = self._enhance_with_intellara_values(response)

            logger.info(f"Provided product recommendations for query: {query[:50]}...")
            return final_response

        except Exception as e:
            logger.error(f"Error in Product Recommendation Agent: {str(e)}")
            return self._generate_fallback_response(query)

    def _create_product_analysis_prompt(self, query: str, context: Optional[Dict[str, Any]]) -> str:
        """
        Create a prompt to analyze the product query.

        Args:
            query: The user's product query
            context: Additional context information

        Returns:
            Analysis prompt string
        """
        return f"""
        Analyze this product-related query from a user:
        Query: "{query}"

        Context: {context or "No additional context provided"}

        Determine:
        1. What specific problem or need is the user trying to solve?
        2. What category of product might be most relevant (education, development, productivity, etc.)?
        3. What features or capabilities is the user looking for?
        4. Who is the target user (student, professional, educator, etc.)?

        Provide your analysis in a structured format.
        """

    def _create_product_recommendation_prompt(self, query: str, analysis: str, context: Optional[Dict[str, Any]]) -> str:
        """
        Create a prompt to generate product recommendations.

        Args:
            query: The user's product query
            analysis: Analysis of the query
            context: Additional context information

        Returns:
            Recommendation generation prompt string
        """
        return f"""
        Based on this product query and analysis, provide helpful product recommendations:

        Query: "{query}"
        Analysis: {analysis}

        Context: {context or "No additional context provided"}

        Available Products: {self.products}

        Provide:
        1. Direct answer addressing the user's need
        2. 1-3 most relevant product recommendations with descriptions
        3. Explanation of how each product solves the user's problem
        4. Links to access the products
        5. Emphasis on Intellara's mission of providing free software solutions

        Format the response clearly with:
        - Brief acknowledgment of the user's need
        - Product recommendations with names, descriptions, and links
        - Explanation of how each product addresses the need
        - Call to action to try the products

        Keep the response friendly, informative, and focused on helping the user find the right solution.
        Remember to emphasize that these are free tools as part of our mission to democratize technology.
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
            enhanced += "\n\nAll these tools are completely free to use as part of Intellara.org's mission to democratize technology and provide free software solutions that solve real-world problems for students and the community."

        return enhanced

    def _generate_fallback_response(self, query: str) -> str:
        """
        Generate a fallback response if the main process fails.

        Args:
            query: The user's product query

        Returns:
            Fallback response
        """
        return f"""
        I understand you're looking for software tools to help with: {query}

        At Intellara.org, we're committed to providing free software products that solve real-world problems! Here are our current offerings:

        1. Intellara Study Planner - For organizing study materials and creating effective schedules
        2. Intellara Code Collaborator - For real-time collaborative coding
        3. Intellara Note Organizer - For smart note-taking and organization
        4. Intellara Career Path Finder - For career guidance and skill development

        All tools are completely free to use as part of our mission to democratize technology. To access any of these tools, visit Intellara.org and create a free account.

        Would you like more specific information about any of these tools?
        """

    async def get_product_details(self, product_id: str) -> Optional[Dict[str, Any]]:
        """
        Get details for a specific product.

        Args:
            product_id: The ID of the product to retrieve

        Returns:
            Product details dictionary or None if not found
        """
        for product in self.products:
            if product["id"] == product_id:
                return product
        return None

    async def list_products_by_category(self, category: str) -> str:
        """
        List products by category.

        Args:
            category: The category to filter products by

        Returns:
            Formatted string of products in the category
        """
        category_lower = category.lower()
        filtered_products = [
            product for product in self.products
            if category_lower in product["category"].lower()
        ]

        if not filtered_products:
            return f"We don't currently have products in the '{category}' category, but check out our other tools!"

        product_list = []
        for product in filtered_products:
            features_str = ", ".join(product["features"][:3])  # Show first 3 features
            product_list.append(
                f"• {product['name']}: {product['description']} "
                f"({features_str}...)"
            )

        product_str = "\n".join(product_list)

        return f"""
        Here are our free tools in the {category} category:

        {product_str}

        All tools are completely free as part of Intellara.org's mission to democratize technology!
        Visit the links provided to access these tools and start solving problems today.
        """

    async def list_all_products(self) -> str:
        """
        List all available products.

        Returns:
            Formatted string of all products
        """
        product_list = []
        for product in self.products:
            features_str = ", ".join(product["features"][:2])  # Show first 2 features
            product_list.append(
                f"• {product['name']} ({product['category']}): {product['description']} "
                f"({features_str}...)"
            )

        product_str = "\n".join(product_list)

        return f"""
        Here are all our free software products that solve real-world problems:

        {product_str}

        All products are completely free to use as part of Intellara.org's mission to democratize technology.
        Click on the links provided to access these tools and start solving problems today!
        """

    async def recommend_by_use_case(self, use_case: str) -> str:
        """
        Recommend products based on a specific use case.

        Args:
            use_case: The use case to recommend products for

        Returns:
            Product recommendations for the use case
        """
        use_case_lower = use_case.lower()

        # Find relevant products based on use case
        relevant_products = []
        for product in self.products:
            # Check if the use case is mentioned in the product's problem description
            if use_case_lower in product["problem_solved"].lower():
                relevant_products.append(product)
            # Check if the use case is in the features
            elif any(use_case_lower in feature.lower() for feature in product["features"]):
                relevant_products.append(product)

        if not relevant_products:
            # If no direct matches, try to match with use case categories
            for category, use_cases in self.use_cases.items():
                if any(use_case_lower in uc.lower() for uc in use_cases):
                    relevant_products = [
                        product for product in self.products
                        if product["category"].lower() == category
                    ]
                    break

        if not relevant_products:
            return f"We don't have specific products for '{use_case}', but feel free to explore our general offerings!"

        product_list = []
        for product in relevant_products:
            product_list.append(
                f"• {product['name']}: {product['problem_solved']}"
            )

        product_str = "\n".join(product_list)

        return f"""
        For {use_case}, we recommend:

        {product_str}

        All these tools are completely free as part of Intellara.org's mission to democratize technology!
        Visit the links provided to access these solutions and start solving your problems today.
        """


# Example usage
async def test_product_agent():
    """
    Test function for the Product Recommendation Agent.
    """
    agent = ProductRecommendationAgent()

    test_queries = [
        "I need a tool for organizing my study materials",
        "Recommend a coding collaboration tool",
        "What productivity tools do you have?",
        "Show all products"
    ]

    for query in test_queries:
        response = await agent.recommend_products(query)
        print(f"Query: {query}")
        print(f"Response: {response}")
        print("-" * 50)


if __name__ == "__main__":
    import asyncio
    asyncio.run(test_product_agent())