# 🚀 Hyria - AI Recruiting Assistant

[![CI](https://github.com/alcyenna/hyria/actions/workflows/ci.yml/badge.svg)](https://github.com/alcyenna/hyria/actions/workflows/ci.yml)
[![Docker](https://img.shields.io/badge/docker-%230db7ed.svg?style=flat&logo=docker&logoColor=white)](https://www.docker.com/)
[![Streamlit](https://img.shields.io/badge/streamlit-FF4B4B.svg?style=flat&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![FastAPI](https://img.shields.io/badge/FastAPI-005571.svg?style=flat&logo=fastapi)](https://fastapi.tiangolo.com/)

> **A modern, containerized AI-powered recruiting platform** combining Streamlit frontend with FastAPI backend for intelligent candidate management and job matching.

## 🎯 Overview

Hyria transforms traditional recruiting workflows by leveraging AI to streamline candidate evaluation and job matching. Built as a full-stack application, it provides recruiters with an intuitive interface to manage job postings, analyze candidate profiles, and extract insights from CVs using advanced NLP techniques.

### ✨ Key Features

- **🎨 Modern UI**: Clean Streamlit interface for job browsing and candidate management
- **🔧 RESTful API**: Comprehensive FastAPI backend with automatic documentation
- **🤖 AI Integration**: LLM-powered CV parsing and skill extraction
- **📊 Data Analytics**: Advanced filtering and scoring algorithms
- **🐳 Containerized**: Fully dockerized for easy deployment and scaling
- **🧪 Tested**: Comprehensive test suite with CI/CD pipeline
- **📚 Documented**: Complete API documentation with Swagger UI

## 🏗️ Architecture

```
┌─────────────────┐    ┌─────────────────┐
│   Streamlit     │    │    FastAPI      │
│   Frontend      │◄──►│    Backend      │
│   (Port 8501)   │    │   (Port 8000)   │
└─────────────────┘    └─────────────────┘
         │                       │
         └───────────────────────┼───────────────────────┐
                                 │                       │
                    ┌─────────────▼─────────────┐    ┌───▼────┐
                    │      Docker Compose        │    │  AI/LLM│
                    │      Orchestration         │    │Services│
                    └────────────────────────────┘    └────────┘
```

## 🚀 Quick Start

### Prerequisites

- **Docker** & **Docker Compose**
- **Git** (for cloning)

### Installation & Run

1. **Clone the repository**
   ```bash
   git clone https://github.com/alcyenna/hyria.git
   cd hyria
   ```

2. **Start the application**
   ```bash
   docker compose up -d --build
   ```

3. **Access the services**
   - **Frontend**: http://localhost:8501
   - **Backend API**: http://localhost:8000/docs
   - **API ReDoc**: http://localhost:8000/redoc

### 🎮 What You Can Do

- **Browse Job Postings**: Navigate through available positions with advanced filtering
- **Manage Candidates**: View detailed candidate profiles and CV information
- **AI-Powered Analysis**: Upload CVs and extract skills, experience, and qualifications
- **API Exploration**: Test endpoints using the interactive Swagger documentation

## 📁 Project Structure

```
hyria/
├── 📄 docker-compose.yml          # Multi-service orchestration
├── 📄 README.md                   # This file
├── 📄 .env.example                # Environment variables template
├── 📁 .github/workflows/          # CI/CD pipeline
│   └── ci.yml                     # GitHub Actions workflow
├── 📁 backend_/                   # FastAPI Backend
│   ├── 🐳 Dockerfile              # Backend container config
│   ├── 📄 main.py                 # FastAPI application entry
│   ├── 📄 V0.py                   # API routes & logic
│   ├── 📄 requirements.txt        # Python dependencies
│   └── 📁 tests/                  # Backend test suite
└── 📁 frontend_/                  # Streamlit Frontend
    ├── 🐳 Dockerfile              # Frontend container config
    ├── 📄 requirements.txt        # Python dependencies
    ├── 📄 pytest.ini             # Test configuration
    ├── 📁 app/                    # Main application package
    │   ├── 📄 acceuil.py          # Homepage & navigation
    │   ├── 📄 data_utils.py       # Data processing utilities
    │   ├── 📄 ui_utils.py         # UI helper functions
    │   └── 📁 pages/              # Application pages
    │       ├── 📄 postes.py       # Job listings page
    │       └── 📄 candidate_profile.py # Candidate details
    └── 📁 tests/                  # Frontend test suite
        └── 📄 test_data_utils.py  # Data utility tests
```

## 🧪 Testing

### Run Tests Locally

```bash
# Test frontend (data processing layer)
docker compose run --rm frontend pytest -q

# Test backend (API layer)
docker compose run --rm backend pytest -q

# Expected output: All tests passing ✅
```

### CI/CD Pipeline

The project includes a comprehensive GitHub Actions workflow that:
- ✅ Runs tests on every push and pull request
- 🐳 Builds Docker images automatically
- 📦 Publishes to DockerHub (when secrets are configured)

## 🔧 Configuration

### Environment Variables

Copy `.env.example` to `.env` and configure:

```bash
# Optional: LLM API keys for advanced features
OPENAI_API_KEY=your_openai_key
MISTRAL_API_KEY=your_mistral_key

# Database configuration (if needed)
DATABASE_URL=postgresql://user:pass@localhost/db
```

### Docker Services

The application runs with two main services:

- **Frontend**: Streamlit app with modern UI components
- **Backend**: FastAPI server with comprehensive API endpoints

## 📚 API Documentation

Once running, explore the API:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **OpenAPI Schema**: http://localhost:8000/openapi.json

### Key Endpoints

- `GET /jobs` - List all job postings
- `GET /candidates` - Retrieve candidate profiles
- `POST /upload-cv` - Process CV files with AI
- `GET /health` - Service health check

## 🐳 Docker Deployment

### Build Images

```bash
# Build all services
docker compose build

# Build specific service
docker compose build frontend
docker compose build backend
```

### Publish to Registry

```bash
# Login to DockerHub
docker login

# Tag and push images
docker tag hyria-frontend:latest YOUR_USERNAME/hyria-frontend:latest
docker tag hyria-backend:latest YOUR_USERNAME/hyria-backend:latest

docker push YOUR_USERNAME/hyria-frontend:latest
docker push YOUR_USERNAME/hyria-backend:latest
```

## 🛠️ Development

### Local Development Setup

1. **Clone and setup**
   ```bash
   git clone https://github.com/alcyenna/hyria.git
   cd hyria
   ```

2. **Install dependencies**
   ```bash
   # Frontend
   cd frontend_
   pip install -r requirements.txt

   # Backend
   cd ../backend_
   pip install -r requirements.txt
   ```

3. **Run locally**
   ```bash
   # Terminal 1: Backend
   cd backend_ && python main.py

   # Terminal 2: Frontend
   cd frontend_ && streamlit run app/acceuil.py
   ```

## 📊 Performance & Monitoring

- **Health Checks**: Built-in endpoints for service monitoring
- **Logging**: Comprehensive logging for debugging and monitoring
- **Metrics**: API performance tracking and analytics

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🎓 Course Assignment Deliverables

This project fulfills all requirements for the **Streamlit App Course Final Project**:

- ✅ **Streamlit Application**: Modern, interactive frontend
- ✅ **Containerization**: Full Docker Compose setup
- ✅ **Git Repository**: Well-documented GitHub repo
- ✅ **Testing**: Comprehensive test suite
- ✅ **CI/CD**: Automated GitHub Actions workflow
- ✅ **Documentation**: Complete API and setup documentation

### Submission Links

- **GitHub Repository**: https://github.com/alcyenna/hyria
- **DockerHub Images**: `alcyenna/hyria-frontend:latest`, `alcyenna/hyria-backend:latest`

---

<div align="center">

**Built with ❤️ for modern recruiting workflows**

[⭐ Star this repo](https://github.com/alcyenna/hyria) | [🐛 Report Issues](https://github.com/alcyenna/hyria/issues) | [💬 Discussions](https://github.com/alcyenna/hyria/discussions)

</div>