
# Job Management System

A backend application developed using Python, FastAPI, and PostgreSQL to manage candidate information.

## Technologies Used
- Python
- FastAPI
- PostgreSQL
- Psycopg
- Pydantic
- Git & GitHub

## Features
- Register new candidates
- View all candidates
- View candidate by ID
- Update candidate details
- Delete candidates
- Email validation
- PostgreSQL database integration

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | /register | Register candidate |
| GET | /candidates | Get all candidates |
| GET | /candidates/{candidate_id} | Get candidate by ID |
| PUT | /candidates/{candidate_id} | Update candidate |
| DELETE | /candidates/{candidate_id} | Delete candidate |

## Installation

1. Clone the repository.
2. Install dependencies:

   pip install -r requirements.txt

3. Configure PostgreSQL credentials in `.env`.
4. Start the application:

   uvicorn main:app --reload

5. Open API documentation:

   http://127.0.0.1:8000/docs

## Database
PostgreSQL is used to store candidate information.

## Author
Sneha Bhusari
