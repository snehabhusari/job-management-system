
from database import create_candidates_table

try:
    create_candidates_table()
except Exception as e:
    print("Error:", e)
