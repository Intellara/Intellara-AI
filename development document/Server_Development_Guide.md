# Intellara.org Agentic AI Chatbot - Server Development Guide

## Overview
The Intellara.org Agentic AI Chatbot is a sophisticated, command-driven multi-agent system designed to democratize education and technology for all students. This system implements a modular, scalable architecture with specialized AI agents that work together to provide comprehensive educational support.

## Architecture

### Multi-Agent System
The system follows a multi-agent architecture with the following specialized agents:

1. **Intent Analyzer Agent**: Analyzes user input to determine intent and select appropriate agents
2. **Education Advisor Agent**: Provides educational advice, study guidance, and learning path suggestions
3. **Course & Certification Agent**: Handles course enrollment, certification information, and verification
4. **Product Recommendation Agent**: Recommends free software products and tools that solve real-world problems
5. **Technical Support Agent**: Provides troubleshooting assistance and support
6. **General Knowledge / FAQ Agent**: Handles general questions and frequently asked questions
7. **System Orchestrator Agent**: Coordinates between all agents and manages the overall workflow

## Features

### Free Education Focus
- All services align with Intellara's mission to democratize education
- Educational content prioritized in responses
- Student-centered design and functionality

### Multi-Agent Coordination
- Agents collaborate to provide comprehensive responses
- Intelligent routing based on user intent
- Seamless handoff between specialized agents

### OpenRouter Integration
- Leverages various LLMs for intelligent responses
- Configurable model selection via environment variables
- Scalable AI service integration

### Supabase Integration
- Handles authentication, database, and storage needs
- Secure user data management
- Real-time database capabilities

### Modular Design
- Clean, scalable architecture that's easy to extend
- Well-defined interfaces between components
- Separation of concerns in agent responsibilities

### Production Ready
- Built with best practices for security, performance, and maintainability
- Health check endpoints for monitoring
- Proper error handling and logging

## Setup and Installation

### Prerequisites
- Python 3.14+
- uv package manager

### Installation Steps
1. Clone the repository
2. Navigate to the server directory: `cd server`
3. Install dependencies: `uv sync`
4. Set up environment variables (see `.env.example`)

### Environment Variables
Create a `.env` file with the following variables:

```env
OPENROUTER_API_KEY=your_openrouter_api_key
OPENROUTER_MODEL=openai/gpt-4o
SUPABASE_URL=your_supabase_url
SUPABASE_KEY=your_supabase_key
DEBUG=True
```

## Running the Application

### Development Mode
```bash
# Using uv (recommended)
uv run python main.py

# Or using uvicorn directly
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### Production Mode
For production deployments, use a production-ready ASGI server configuration with appropriate security and performance settings.

## API Endpoints

### Available Endpoints
- `GET /` - Root endpoint with system information
- `POST /chat` - Main chat endpoint for user interactions
- `GET /health` - Health check endpoint

### Chat Endpoint Details
- Accepts POST requests with user input
- Routes requests to appropriate agents based on intent
- Returns structured responses with confidence indicators
- Maintains conversation context when applicable

## Supabase Integration

### Capabilities
- User authentication and management
- Storing chat interactions for continuity
- Managing course enrollments
- Handling certification data
- Secure data storage and retrieval

### Implementation Details
- Supabase client initialized at application startup
- Proper error handling for database operations
- Secure authentication token management
- Real-time data synchronization where appropriate

## Agent Architecture

### Intent Analyzer Agent
- Responsible for understanding user input
- Determines which specialized agent to route the request to
- Implements natural language processing for intent classification
- Maintains context for multi-turn conversations

### Education Advisor Agent
- Provides personalized educational advice
- Creates learning path recommendations
- Offers study guidance and resources
- Tracks learning progress and adapts recommendations

### Course & Certification Agent
- Manages course enrollment processes
- Provides certification information and requirements
- Handles verification procedures
- Maintains records of student achievements

### Product Recommendation Agent
- Identifies and recommends free software tools
- Focuses on solutions that solve real-world problems
- Evaluates products based on educational value
- Provides installation and usage guidance

### Technical Support Agent
- Offers troubleshooting assistance
- Provides technical documentation
- Guides users through common issues
- Escalates complex problems appropriately

### General Knowledge / FAQ Agent
- Handles common questions and requests
- Provides factual information
- Directs users to appropriate resources
- Maintains knowledge base of frequently asked questions

### System Orchestrator Agent
- Coordinates between all specialized agents
- Manages the overall workflow
- Ensures seamless user experience
- Handles error recovery and fallback procedures

## Development Best Practices

### Code Organization
- Separate modules for each agent type
- Clear interfaces between components
- Consistent naming conventions
- Comprehensive documentation

### Error Handling
- Graceful degradation when services are unavailable
- Proper logging for debugging and monitoring
- User-friendly error messages
- Fallback mechanisms for critical functions

### Security Considerations
- Validate all user inputs
- Sanitize data before processing
- Implement rate limiting
- Secure API key management
- Proper authentication and authorization

### Performance Optimization
- Efficient database queries
- Caching for frequently accessed data
- Asynchronous processing where appropriate
- Resource management and cleanup

## Testing Strategy

### Unit Tests
- Test individual agent functionalities
- Verify business logic correctness
- Mock external service dependencies
- Ensure proper error handling

### Integration Tests
- Test agent coordination
- Verify API endpoint functionality
- Validate database operations
- Confirm external service integrations

### End-to-End Tests
- Simulate complete user workflows
- Test multi-agent collaboration
- Validate response quality and accuracy
- Ensure system reliability under load

## Monitoring and Logging

### Health Checks
- Regular health check endpoint availability
- Monitor agent responsiveness
- Track system performance metrics
- Alert on service degradation

### Logging Standards
- Structured logging for easy analysis
- Different log levels for various scenarios
- Secure handling of sensitive information
- Log rotation and retention policies

## Deployment Guidelines

### Production Configuration
- Disable debug mode in production
- Configure proper environment variables
- Set up SSL certificates for secure connections
- Implement proper backup strategies

### Scaling Considerations
- Horizontal scaling for increased load
- Database connection pooling
- Load balancing configuration
- CDN integration for static assets

## Contributing

We welcome contributions that align with our mission to democratize education. When contributing:

1. Follow the existing code style and architecture patterns
2. Maintain focus on educational objectives
3. Ensure new features enhance the learning experience
4. Write comprehensive tests for new functionality
5. Update documentation as needed
6. Consider accessibility and inclusivity in design decisions

## Troubleshooting

### Common Issues
1. API key configuration problems
2. Database connection issues
3. Agent routing failures
4. Performance bottlenecks
5. Authentication problems

### Debugging Strategies
- Enable debug logging for detailed insights
- Monitor API response times and error rates
- Check external service availability
- Validate environment variable configurations
- Review recent code changes for potential regressions