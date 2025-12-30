# Intellara-AI Environment Setup and Deployment Guide

## Overview
This document provides comprehensive guidance on setting up the development environment and deploying the Intellara-AI application. It covers both client and server environments, as well as production deployment considerations.

## Development Environment Setup

### System Requirements
- Operating System: Windows, macOS, or Linux
- Node.js (v16 or higher) for client development
- Python 3.14+ for server development
- uv package manager for Python dependencies
- Git for version control
- A code editor (VS Code recommended)

### Development Environment Variables

#### Client Environment Variables
Create `client/.env.local` with the following variables:

```env
NEXT_PUBLIC_API_BASE=http://localhost:8000
NEXT_PUBLIC_SUPABASE_URL=https://YOUR_PROJECT.supabase.co
NEXT_PUBLIC_SUPABASE_ANON_KEY=YOUR_SUPABASE_ANON_KEY
```

#### Server Environment Variables
Create `server/.env` with the following variables:

```env
OPENROUTER_API_KEY=your_openrouter_api_key
OPENROUTER_MODEL=openai/gpt-4o
SUPABASE_URL=your_supabase_url
SUPABASE_KEY=your_supabase_key
DEBUG=True
```

### Setting Up the Development Environment

#### Client Setup
1. Navigate to the client directory: `cd client`
2. Install dependencies: `npm install` (or `bun install`, `yarn install`, `pnpm install`)
3. Verify environment variables are properly configured
4. Start the development server: `npm run dev`

#### Server Setup
1. Navigate to the server directory: `cd server`
2. Install dependencies: `uv sync`
3. Verify environment variables are properly configured
4. Start the development server: `uv run python main.py`

## Production Environment Configuration

### Production Environment Variables

#### Client Production Variables
For production deployments, ensure these variables are configured in your hosting environment:

```env
NEXT_PUBLIC_API_BASE=https://your-production-domain.com
NEXT_PUBLIC_SUPABASE_URL=https://your-project.supabase.co
NEXT_PUBLIC_SUPABASE_ANON_KEY=your_production_supabase_anon_key
```

#### Server Production Variables
For production deployments, use these secure configurations:

```env
OPENROUTER_API_KEY=your_production_openrouter_api_key
OPENROUTER_MODEL=openai/gpt-4o
SUPABASE_URL=your_production_supabase_url
SUPABASE_KEY=your_production_supabase_key
DEBUG=False
```

## Deployment Strategies

### Client Deployment

#### Vercel Deployment (Recommended)
1. Connect your GitHub repository to Vercel
2. Configure build settings:
   - Build Command: `npm run build`
   - Output Directory: `out` (for Next.js)
   - Root Directory: `client`
3. Add environment variables in Vercel dashboard
4. Deploy automatically on git push or manually

#### Other Platforms
The client application can be deployed on any Node-friendly platform that supports Next.js applications.

### Server Deployment

#### Platform Options
1. **Heroku**: Python buildpack with proper Procfile configuration
2. **Railway**: Easy Python deployment with environment variable management
3. **DigitalOcean App Platform**: Scalable Python application hosting
4. **AWS Elastic Beanstalk**: Managed application deployment
5. **Google Cloud Run**: Containerized deployment option

#### Deployment Configuration
Create a `Procfile` for platforms like Heroku:

```
web: uvicorn main:app --host 0.0.0.0 --port $PORT
```

Or use the platform's specific configuration for Python ASGI applications.

### Docker Deployment (Alternative)
For containerized deployment, create a Dockerfile for each service:

#### Client Dockerfile
```dockerfile
FROM node:18-alpine
WORKDIR /app
COPY client/package*.json ./
RUN npm ci --only=production
COPY client/ ./
RUN npm run build
EXPOSE 3000
CMD ["npm", "start"]
```

#### Server Dockerfile
```dockerfile
FROM python:3.14-slim
WORKDIR /app
COPY server/requirements.txt .
RUN pip install uv && uv pip install -r requirements.txt
COPY server/ ./
EXPOSE 8000
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

## CI/CD Pipeline Configuration

### GitHub Actions Example
Create `.github/workflows/deploy.yml`:

```yaml
name: Deploy to Production

on:
  push:
    branches: [main]

jobs:
  deploy-client:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Deploy to Vercel
        run: |
          # Vercel deployment steps

  deploy-server:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Deploy to Platform
        run: |
          # Server deployment steps
```

## Database and External Services

### Supabase Configuration
1. Create a Supabase project at https://supabase.com
2. Configure authentication settings
3. Set up required database tables
4. Generate API keys for production use
5. Configure Row Level Security (RLS) policies as needed

### OpenRouter Configuration
1. Create an account at https://openrouter.ai
2. Obtain API keys for production use
3. Configure rate limits and usage monitoring
4. Set up billing for production usage

## Security Considerations

### Environment Variables Security
- Never commit environment variables to version control
- Use different keys for development and production
- Rotate API keys regularly
- Use platform-specific secret management when available

### HTTPS Configuration
- Ensure all production deployments use HTTPS
- Configure proper SSL certificates
- Redirect HTTP traffic to HTTPS
- Use secure headers in production

### Authentication Security
- Implement proper session management
- Use secure token storage
- Implement rate limiting
- Validate all user inputs

## Monitoring and Logging

### Application Monitoring
- Implement health check endpoints
- Monitor response times and error rates
- Set up alerts for critical issues
- Track usage metrics

### Logging Configuration
- Use structured logging formats
- Implement log rotation
- Secure sensitive information in logs
- Centralize logs for analysis

## Performance Optimization

### Client Optimization
- Implement code splitting
- Optimize images and assets
- Use caching strategies
- Minimize bundle size

### Server Optimization
- Implement database connection pooling
- Use caching for frequently accessed data
- Optimize database queries
- Monitor resource usage

## Troubleshooting Common Issues

### Environment Setup Issues
1. **Python version mismatch**: Ensure Python 3.14+ is installed
2. **Node.js version issues**: Use Node.js v16 or higher
3. **Missing dependencies**: Run installation commands in correct directories
4. **Environment variable errors**: Verify all required variables are set

### Deployment Issues
1. **Build failures**: Check for syntax errors and missing dependencies
2. **Environment variable issues**: Verify variables are properly configured in deployment environment
3. **Database connection problems**: Check connection strings and credentials
4. **API key issues**: Verify API keys have proper permissions

### Performance Issues
1. **Slow response times**: Monitor resource usage and optimize queries
2. **High memory usage**: Implement proper resource cleanup
3. **Database bottlenecks**: Optimize queries and use indexing appropriately

## Backup and Recovery

### Database Backups
- Configure automated database backups
- Test backup restoration procedures
- Store backups securely with appropriate access controls
- Implement retention policies

### Application Backups
- Maintain version control for all code
- Document deployment procedures
- Create rollback procedures
- Test recovery procedures regularly