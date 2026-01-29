from app.database import SessionLocal
from app.services.ai_query import ask_property_ai

db = SessionLocal()

question = "Is the property legally documented and registered?"

answer = ask_property_ai(question, db)

print("\n🧠 AI ANSWER:\n")
print(answer)

db.close()
