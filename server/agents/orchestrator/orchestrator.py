import logging
from typing import Dict, Any, Optional, List
from datetime import datetime

from schemas.chat import ChatRequest, IntentClassification
from agents.education_agent.education_agent import EducationAdvisorAgent
from agents.certification_agent.certification_agent import CertificationAgent
from agents.product_agent.product_agent import ProductRecommendationAgent
from agents.support_agent.support_agent import TechnicalSupportAgent
from agents.orchestrator.general_knowledge_agent import GeneralKnowledgeAgent

logger = logging.getLogger(__name__)


class OrchestratorAgent:
    """
    System Orchestrator Agent (Controller) for the Intellara.org Agentic AI Chatbot.

    This agent serves as the central controller that coordinates between different
    specialized agents. It receives intent classifications from the Intent Analyzer
    and routes requests to the appropriate specialized agent, then aggregates
    responses as needed.
    """

    def __init__(self):
        # Initialize all specialized agents
        self.education_agent = EducationAdvisorAgent()
        self.certification_agent = CertificationAgent()
        self.product_agent = ProductRecommendationAgent()
        self.support_agent = TechnicalSupportAgent()
        self.general_knowledge_agent = GeneralKnowledgeAgent()

        # Map agent names to actual agent instances
        self.agent_map = {
            "EducationAdvisorAgent": self.education_agent,
            "CertificationAgent": self.certification_agent,
            "ProductRecommendationAgent": self.product_agent,
            "TechnicalSupportAgent": self.support_agent,
            "GeneralKnowledgeAgent": self.general_knowledge_agent
        }

        logger.info("Orchestrator Agent initialized with all specialized agents")

    async def process_request(self, request: ChatRequest, intent: IntentClassification) -> str:
        """
        Process a chat request by routing it to the appropriate agent based on intent.

        Args:
            request: The original chat request
            intent: The classified intent with selected agent

        Returns:
            Response from the appropriate agent
        """
        try:
            # Get the selected agent
            agent_name = intent.selected_agent
            agent = self.agent_map.get(agent_name)

            if not agent:
                logger.error(f"Agent not found: {agent_name}")
                return await self._handle_unknown_agent(request.message, request.context)

            # Log the routing decision
            logger.info(f"Routing request to {agent_name} with intent: {intent.primary_intent}")

            # Process based on the specific agent type
            response = await self._route_to_agent(agent_name, agent, request.message, request.context)

            # Add confidence indicator if the intent confidence was low
            if intent.confidence < 0.6:
                response += f"\n\n*Note: This response is based on my best understanding of your request. If it doesn't fully address your question, please provide more details.*"

            return response

        except Exception as e:
            logger.error(f"Error in Orchestrator processing: {str(e)}")
            return await self._handle_processing_error(request.message)

    async def _route_to_agent(self, agent_name: str, agent: Any, message: str, context: Optional[Dict[str, Any]]) -> str:
        """
        Route the message to the appropriate agent method based on agent type.

        Args:
            agent_name: Name of the agent to route to
            agent: The agent instance
            message: The user's message
            context: Additional context information

        Returns:
            Response from the agent
        """
        try:
            if agent_name == "EducationAdvisorAgent":
                return await agent.provide_education_advice(message, context)
            elif agent_name == "CertificationAgent":
                return await agent.handle_certification_query(message, context)
            elif agent_name == "ProductRecommendationAgent":
                return await agent.recommend_products(message, context)
            elif agent_name == "TechnicalSupportAgent":
                return await agent.handle_support_request(message, context)
            elif agent_name == "GeneralKnowledgeAgent":
                # First check if it's a specific FAQ
                faq_response = await agent.search_faq(message)
                if faq_response:
                    return f"{faq_response['answer']}\n\n*This is a frequently asked question. For more FAQs, ask 'Show all FAQs'.*"
                else:
                    return await agent.handle_general_knowledge_query(message, context)
            else:
                # Fallback to general knowledge for unknown agent types
                return await self.general_knowledge_agent.handle_general_knowledge_query(message, context)

        except Exception as e:
            logger.error(f"Error routing to agent {agent_name}: {str(e)}")
            # Fallback to general knowledge agent
            return await self.general_knowledge_agent.handle_general_knowledge_query(
                message, context
            )

    async def process_multi_agent_request(self, request: ChatRequest, intents: List[IntentClassification]) -> str:
        """
        Process a request that requires multiple agents to collaborate.

        Args:
            request: The original chat request
            intents: List of multiple classified intents

        Returns:
            Aggregated response from multiple agents
        """
        try:
            responses = []
            primary_intent = max(intents, key=lambda x: x.confidence)

            # Process primary intent first
            primary_response = await self.process_request(request, primary_intent)
            responses.append({
                "agent": primary_intent.selected_agent,
                "response": primary_response,
                "intent": primary_intent.primary_intent
            })

            # Process secondary intents if confidence is high enough
            for intent in intents:
                if intent != primary_intent and intent.confidence > 0.4:
                    secondary_response = await self.process_request(
                        ChatRequest(message=request.message, context=request.context),
                        intent
                    )
                    responses.append({
                        "agent": intent.selected_agent,
                        "response": secondary_response,
                        "intent": intent.primary_intent
                    })

            # Aggregate responses
            return await self._aggregate_responses(responses, request.message)

        except Exception as e:
            logger.error(f"Error in multi-agent processing: {str(e)}")
            return await self.general_knowledge_agent.handle_general_knowledge_query(request.message)

    async def _aggregate_responses(self, responses: List[Dict[str, Any]], original_query: str) -> str:
        """
        Aggregate responses from multiple agents into a cohesive response.

        Args:
            responses: List of responses from different agents
            original_query: The original user query

        Returns:
            Aggregated response
        """
        try:
            # Start with the primary response
            primary_response = responses[0]["response"]

            if len(responses) == 1:
                return primary_response

            # Add secondary responses as additional information
            aggregated_parts = [primary_response]

            for i, response_data in enumerate(responses[1:], 1):
                agent_name = response_data["agent"].replace("Agent", "")
                additional_info = f"\n\nAdditional information from {agent_name} regarding {response_data['intent'].replace('_', ' ').title()}:\n{response_data['response']}"
                aggregated_parts.append(additional_info)

            # Add a header if multiple responses were combined
            if len(responses) > 1:
                header = f"I've addressed different aspects of your query. Here's what I found:\n\n"
                return header + "".join(aggregated_parts)
            else:
                return primary_response

        except Exception as e:
            logger.error(f"Error aggregating responses: {str(e)}")
            # Return the primary response if aggregation fails
            return responses[0]["response"] if responses else "I'm having trouble processing your request. Could you please rephrase your question?"

    async def _handle_unknown_agent(self, message: str, context: Optional[Dict[str, Any]]) -> str:
        """
        Handle requests where the selected agent is unknown.

        Args:
            message: The user's message
            context: Additional context information

        Returns:
            Fallback response
        """
        logger.warning(f"Unknown agent requested, routing to general knowledge agent: {message}")
        return await self.general_knowledge_agent.handle_general_knowledge_query(message, context)

    async def _handle_processing_error(self, message: str) -> str:
        """
        Handle errors that occur during request processing.

        Args:
            message: The user's original message

        Returns:
            Error handling response
        """
        logger.warning(f"Processing error occurred, providing fallback response for: {message}")
        return (
            f"I apologize, but I'm having trouble processing your request: '{message[:50]}...'\n\n"
            "Let me provide you with some general information about Intellara.org:\n\n"
            "Intellara.org is dedicated to democratizing education & technology for all students. "
            "We offer completely free courses, certifications, and software tools to help you learn and grow.\n\n"
            "Please try rephrasing your question or ask about specific topics like courses, certifications, "
            "software tools, or technical support, and I'll do my best to assist you."
        )

    async def get_agent_status(self) -> Dict[str, Any]:
        """
        Get the status of all agents managed by the orchestrator.

        Returns:
            Dictionary with status information for each agent
        """
        status = {
            "orchestrator": {
                "status": "active",
                "timestamp": datetime.now().isoformat(),
                "agents_managed": len(self.agent_map)
            },
            "agents": {}
        }

        # Check each agent's basic functionality
        for agent_name, agent in self.agent_map.items():
            try:
                # This is a basic check - in a real system, you might have health check methods
                status["agents"][agent_name] = {
                    "status": "active",
                    "initialized": agent is not None,
                    "last_check": datetime.now().isoformat()
                }
            except Exception as e:
                status["agents"][agent_name] = {
                    "status": "error",
                    "error": str(e),
                    "last_check": datetime.now().isoformat()
                }

        return status

    async def get_available_services(self) -> str:
        """
        Get information about all available services provided by the agent system.

        Returns:
            Formatted string of available services
        """
        services_info = """
        Intellara.org Agentic AI Chatbot Services:

        1. Education Advisory Services
           - Study guidance and planning
           - Learning path recommendations
           - Course suggestions
           - Educational resource recommendations

        2. Course & Certification Services
           - Free course information
           - Certification process guidance
           - Certificate verification
           - Enrollment assistance

        3. Product Recommendation Services
           - Free software tools recommendations
           - Product feature information
           - Use case matching
           - Tool comparison

        4. Technical Support Services
           - Troubleshooting assistance
           - Known issues information
           - FAQ responses
           - Escalation to human support

        5. General Knowledge Services
           - Organization information
           - Mission and values
           - Frequently asked questions
           - Community resources

        All services are provided completely free as part of Intellara.org's mission to democratize education & technology.
        """

        return services_info.strip()


# Example usage
async def test_orchestrator():
    """
    Test function for the Orchestrator Agent.
    """
    from schemas.chat import ChatRequest, IntentClassification

    orchestrator = OrchestratorAgent()

    # Test basic functionality
    status = await orchestrator.get_agent_status()
    print("Agent Status:", status)

    print("\nAvailable Services:")
    services = await orchestrator.get_available_services()
    print(services)


if __name__ == "__main__":
    import asyncio
    asyncio.run(test_orchestrator())