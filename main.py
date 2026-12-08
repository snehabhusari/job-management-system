from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, EmailStr
from database import get_connection

app = FastAPI()


class Candidate(BaseModel):
    name: str
    email: EmailStr
    skills: str


class CandidateUpdate(BaseModel):
    name: str
    email: EmailStr
    skills: str


@app.post("/register")
def register_candidate(candidate: Candidate):

    conn = None

    try:
        conn = get_connection()

        with conn.cursor() as cur:
            cur.execute(
                """
                INSERT INTO candidates (name, email, skills)
                VALUES (%s, %s, %s)
                RETURNING id, name, email, skills;
                """,
                (candidate.name, candidate.email, candidate.skills)
            )

            new_candidate = cur.fetchone()

        conn.commit()

        return {
            "message": "Registration Successful!",
            "candidate": {
                "id": new_candidate[0],
                "name": new_candidate[1],
                "email": new_candidate[2],
                "skills": new_candidate[3]
            }
        }

    except Exception as e:
        if conn:
            conn.rollback()

        raise HTTPException(
            status_code=400,
            detail=str(e)
        )

    finally:
        if conn:
            conn.close()

@app.get("/candidates")
def get_candidates():

    conn = get_connection()

    try:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT id, name, email, skills
                FROM candidates
                ORDER BY id;
            """)

            candidates = cur.fetchall()

        return {
            "total_candidates": len(candidates),
            "candidates": [
                {
                    "id": row[0],
                    "name": row[1],
                    "email": row[2],
                    "skills": row[3]
                }
                for row in candidates
            ]
        }

    finally:
        conn.close()

@app.get("/candidates/{candidate_id}")
def get_candidate(candidate_id: int):

    conn = get_connection()

    try:
        with conn.cursor() as cur:
            cur.execute(
                """
                SELECT id, name, email, skills
                FROM candidates
                WHERE id = %s;
                """,
                (candidate_id,)
            )

            candidate = cur.fetchone()

        if candidate is None:
            raise HTTPException(
                status_code=404,
                detail="Candidate not found"
            )

        return {
            "id": candidate[0],
            "name": candidate[1],
            "email": candidate[2],
            "skills": candidate[3]
        }

    finally:
        conn.close()




@app.put("/candidates/{candidate_id}")
def update_candidate(candidate_id: int, candidate: CandidateUpdate):

    conn = get_connection()

    try:
        with conn.cursor() as cur:
            cur.execute(
                """
                UPDATE candidates
                SET name = %s, email = %s, skills = %s
                WHERE id = %s
                RETURNING id, name, email, skills;
                """,
                (candidate.name, candidate.email,
                 candidate.skills, candidate_id)
            )

            updated_candidate = cur.fetchone()

        if updated_candidate is None:
            raise HTTPException(
                status_code=404,
                detail="Candidate not found"
            )

        conn.commit()

        return {
            "message": "Candidate Updated Successfully!",
            "candidate": {
                "id": updated_candidate[0],
                "name": updated_candidate[1],
                "email": updated_candidate[2],
                "skills": updated_candidate[3]
            }
        }

       

    except HTTPException:
        conn.rollback()
        raise

    except Exception as e:
        conn.rollback()
        raise HTTPException(status_code=400, detail=str(e))

    finally:
        conn.close()

@app.delete("/candidates/{candidate_id}")
def delete_candidate(candidate_id: int):

    conn = get_connection()

    try:
        with conn.cursor() as cur:
            cur.execute(
                """
                DELETE FROM candidates
                WHERE id = %s
                RETURNING id, name, email;
                """,
                (candidate_id,)
            )

            deleted_candidate = cur.fetchone()

        if deleted_candidate is None:
            raise HTTPException(
                status_code=404,
                detail="Candidate not found"
            )

        conn.commit()

        return {
            "message": "Candidate Deleted Successfully!",
            "candidate": {
                "id": deleted_candidate[0],
                "name": deleted_candidate[1],
                "email": deleted_candidate[2]
            }
        }

    
   
    except HTTPException:
        conn.rollback()
        raise

    except Exception as e:
        conn.rollback()
        raise HTTPException(status_code=400, detail=str(e))

    finally:
        conn.close()