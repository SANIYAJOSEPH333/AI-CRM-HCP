# AI-First CRM - HCP Module

## Overview

This project is an AI-powered Healthcare CRM (HCP Module) developed as an internship assignment.

The application allows users to:

- Log doctor interactions
- View interaction history
- Store interaction details in PostgreSQL
- Ask AI questions about stored interactions using natural language

## Tech Stack

### Frontend
- React
- Redux Toolkit
- Axios

### Backend
- FastAPI
- SQLAlchemy
- PostgreSQL

### AI
- Groq LLM
- LangChain

## Features

- Log Healthcare Professional interactions
- View all interactions
- AI-powered question answering
- REST API with FastAPI
- PostgreSQL database integration

## Project Structure

```
AI-CRM-HCP
│
├── backend
├── frontend
├── README.md
```

## Run Backend

```bash
cd backend
uvicorn main:app --reload
```

## Run Frontend

```bash
cd frontend
npm install
npm run dev
```

Backend runs on:

```
http://127.0.0.1:8000
```

Frontend runs on:

```
http://localhost:5173
```