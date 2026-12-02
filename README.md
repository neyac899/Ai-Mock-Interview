AI Mock Interview

A backend platform for practising technical interviews. A user signs up, starts a mock interview, answers technical questions, and receives an AI-generated score (1 to 10) with written feedback. Every attempt is saved so progress and weak topics can be tracked over time.

Status: in development. This project started in December 2026 and is built in public, one milestone at a time. The roadmap below shows what is done and what is next.

Planned Features
User signup and login with JWT authentication
Mock interview sessions with technical questions by topic and difficulty
LLM-generated questions, returned as validated JSON
AI scoring and written feedback for each answer, grounded with retrieval (RAG)
Interview history and analytics: score trends and weak topics
Production basics: validation, rate limiting, logging, automated tests, CI
Planned Tech Stack
API: Python, FastAPI, Pydantic
Database: PostgreSQL, SQLAlchemy, pgvector
Caching: Redis
AI: LLM API with structured outputs and tool calling
DevOps: Docker, GitHub Actions, AWS
Testing: pytest
Roadmap
[ ] Terminal prototype: asks questions, scores answers, saves results
[ ] Database schema: users, sessions, questions, scores
[ ] REST API with PostgreSQL
[ ] JWT authentication and Docker setup
[ ] Tests and Redis caching
[ ] First deployment
[ ] LLM question generation
[ ] AI feedback and scoring
[ ] RAG-grounded feedback with an evaluation set
[ ] Analytics endpoints
[ ] AWS deployment with CI
Getting Started

Setup instructions will be added with the first working version.

Author

Neya, Computer Science and Engineering student,
