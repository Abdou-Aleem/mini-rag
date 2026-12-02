# Mini RAG Project

## Overview
This project aims to build a Mini RAG application.

RAG stands for Retrieval-Augmented Generation.
It allows an AI application to retrieve relevant information
from external documents and use it to generate better answers.

## Technologies
- Python
- FastAPI
- Uvicorn

## Requirements
- Python 3.11
- Conda
- Git

## Installation

1. Clone the repository:

   ```bash
   git clone YOUR_REPOSITORY_URL
   ```

2. Navigate to the project directory:

   ```bash
   cd mini-rag-app
   ```

3. Create and activate the Conda environment:

   ```bash
   conda create -n mini-rag python=3.11
   conda activate mini-rag
   ```

4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## Configuration

Create a `.env` file based on `.env.example`
and add your own environment variables.

## Run the application

1. Activate the mini-rag environment.
2. Install the requirements:

   pip install -r requirements.txt

3. Run the application:

   uvicorn main:app --reload --host 0.0.0.0 --port 8001

4. Open the API:

   http://127.0.0.1:8001

5. Open API documentation:

   http://127.0.0.1:8001/docs

## Postman Collection

The Postman collection is available at:

assets/mini-rag-api.postman_collection.json

## Project Structure

The project structure and its components will be documented
as development progresses.
