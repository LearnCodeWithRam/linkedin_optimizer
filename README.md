# LinkedIn Post Performance Optimization Agent

A comprehensive tool for analyzing and optimizing LinkedIn post performance using AI and machine learning.

## Features

- LinkedIn data synchronization and analysis
- Advanced analytics with time series data
- AI-powered content recommendations
- Engagement prediction
- Automated report generation
- Real-time performance monitoring

## Tech Stack

### Backend
- Django 4.2+ with Django REST Framework
- PostgreSQL 15+ with TimescaleDB
- Redis 7+ for caching and Celery
- MinIO for object storage
- Qdrant for vector storage
- Celery for async tasks

### Frontend
- React 18+ with TypeScript
- Tailwind CSS 3+
- Redux Toolkit
- React Router v6
- Recharts for data visualization
- Axios for API calls

## Prerequisites

- Python 3.10+
- Node.js 18+
- Docker and Docker Compose
- PostgreSQL 15+
- Redis 7+

## Setup Instructions

1. Clone the repository:
   ```bash
   git clone [repository-url]
   cd linkedin_project
   ```

2. Create and activate a Python virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install backend dependencies:
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

4. Install frontend dependencies:
   ```bash
   cd ../frontend
   npm install
   ```

5. Set up environment variables:
   - Copy `.env.example` to `.env`
   - Fill in all required environment variables

6. Start the Docker services:
   ```bash
   docker-compose up -d
   ```

7. Run database migrations:
   ```bash
   cd backend
   python manage.py migrate
   ```

8. Start the development servers:
   - Backend:
     ```bash
     python manage.py runserver
     ```
   - Frontend:
     ```bash
     cd ../frontend
     npm run dev
     ```

## Development

### Backend Development
- The Django admin interface is available at `http://localhost:8000/admin/`
- API documentation is available at `http://localhost:8000/api/docs/`
- Run tests with `python manage.py test`

### Frontend Development
- Development server runs at `http://localhost:3000`
- Run tests with `npm test`
- Build production bundle with `npm run build`

## Contributing

Please read [CONTRIBUTING.md](CONTRIBUTING.md) for details on our code of conduct and the process for submitting pull requests.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.