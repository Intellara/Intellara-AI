# Intellara-AI API Documentation

## Overview
This document provides comprehensive documentation for the Intellara-AI API endpoints, request/response formats, authentication mechanisms, and integration guidelines.

## Base URL
The API base URL varies by environment:

- **Development**: `http://localhost:8000`
- **Production**: `https://your-domain.com` (configured via environment variables)

## Authentication
The API uses multiple authentication mechanisms:

### Supabase Authentication
- Client-side authentication handled via Supabase
- User sessions managed by Supabase Auth
- Access tokens passed in requests when required

### API Key Authentication
- Server-side services authenticated via API keys
- OpenRouter API key for AI model access
- Configured via environment variables

## API Endpoints

### Root Endpoint
- **URL**: `GET /`
- **Description**: Returns system information and API status
- **Authentication**: None required
- **Response**:
  ```json
  {
    "status": "ok",
    "version": "1.0.0",
    "message": "Intellara-AI server is running",
    "timestamp": "2025-01-01T00:00:00Z"
  }
  ```

### Chat Endpoint
- **URL**: `POST /chat`
- **Description**: Main endpoint for chat interactions with the multi-agent system
- **Authentication**: Optional (demo mode supports unauthenticated requests)
- **Request Body**:
  ```json
  {
    "message": "User's message or question",
    "user_id": "optional user identifier",
    "session_id": "optional session identifier",
    "context": {
      "previous_messages": [
        {
          "role": "user|assistant",
          "content": "message content"
        }
      ],
      "user_preferences": {},
      "conversation_metadata": {}
    }
  }
  ```
- **Response**:
  ```json
  {
    "response": "AI-generated response",
    "agent_used": "name of the agent that processed the request",
    "confidence": 0.95,
    "follow_up_suggestions": [
      "Suggested follow-up question 1",
      "Suggested follow-up question 2"
    ],
    "sources": [
      "source information if applicable"
    ],
    "session_id": "session identifier",
    "timestamp": "2025-01-01T00:00:00Z"
  }
  ```

### Health Check Endpoint
- **URL**: `GET /health`
- **Description**: Returns system health status
- **Authentication**: None required
- **Response**:
  ```json
  {
    "status": "healthy",
    "timestamp": "2025-01-01T00:00:00Z",
    "services": {
      "database": "connected",
      "supabase": "connected",
      "ai_service": "available"
    }
  }
  ```

## Request Headers
Common headers for API requests:

- `Content-Type: application/json` - Required for POST requests
- `Authorization: Bearer <token>` - When authentication is required
- `X-Client-Version: <version>` - Optional client version information
- `X-Session-ID: <session_id>` - Optional session tracking

## Response Status Codes
- `200 OK`: Request successful
- `201 Created`: Resource created successfully
- `400 Bad Request`: Invalid request format or parameters
- `401 Unauthorized`: Authentication required or invalid
- `403 Forbidden`: Insufficient permissions
- `404 Not Found`: Requested resource not found
- `429 Too Many Requests`: Rate limit exceeded
- `500 Internal Server Error`: Server error occurred

## Error Response Format
All error responses follow this format:

```json
{
  "error": {
    "code": "ERROR_CODE",
    "message": "Human-readable error message",
    "details": "Additional error details if available",
    "timestamp": "2025-01-01T00:00:00Z"
  }
}
```

## Client Integration Guide

### JavaScript/TypeScript Integration
```javascript
// Example client-side integration
async function sendMessage(message, userId = null, sessionId = null) {
  const response = await fetch(`${process.env.NEXT_PUBLIC_API_BASE}/chat`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({
      message: message,
      user_id: userId,
      session_id: sessionId,
      context: {
        previous_messages: [],
        user_preferences: {},
        conversation_metadata: {}
      }
    })
  });

  if (!response.ok) {
    throw new Error(`API request failed: ${response.statusText}`);
  }

  return await response.json();
}
```

### Error Handling in Client
```javascript
try {
  const result = await sendMessage(userMessage);
  // Handle successful response
  displayResponse(result.response);
  showFollowUpSuggestions(result.follow_up_suggestions);
} catch (error) {
  if (error.status === 429) {
    // Handle rate limiting
    showRateLimitMessage();
  } else {
    // Handle other errors
    showErrorMessage(error.message);
  }
}
```

## Rate Limiting
- API implements rate limiting to prevent abuse
- Default limits: 100 requests per minute per IP
- Exceeding limits returns 429 status code
- Consider implementing exponential backoff in client applications

## CORS Configuration
- API configured to allow requests from configured origins
- Development: `http://localhost:3000`
- Production: configured domain

## Webhook Endpoints (Future Implementation)
Planned webhook endpoints for real-time notifications:
- `POST /webhook/conversation`: Conversation state changes
- `POST /webhook/agent`: Agent status updates
- `POST /webhook/system`: System events and alerts

## Testing the API

### Using cURL
```bash
# Test chat endpoint
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{
    "message": "Hello, how can you help me with my studies?",
    "user_id": "test-user-123",
    "session_id": "session-456"
  }'
```

### Using Python
```python
import requests

response = requests.post(
    "http://localhost:8000/chat",
    json={
        "message": "Hello, how can you help me with my studies?",
        "user_id": "test-user-123",
        "session_id": "session-456"
    }
)

print(response.json())
```

## Security Considerations
- All sensitive data transmitted over HTTPS
- API keys stored securely and never exposed to client
- Input validation on all endpoints
- SQL injection and XSS protection implemented
- Rate limiting to prevent abuse

## Versioning
- API versioning implemented in future releases
- Current version: v1 (no prefix required)
- Backward compatibility maintained when possible

## Monitoring and Analytics
- API usage tracked for analytics
- Response times monitored
- Error rates tracked
- Performance metrics collected

## Support and Feedback
For API-related issues or questions:
- Check the health endpoint for service status
- Review error messages for troubleshooting hints
- Contact support for persistent issues
- Provide feedback through the feedback endpoint (when implemented)