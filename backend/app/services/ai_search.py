import json
from sqlalchemy.orm import Session
from sqlalchemy import or_
from app.models.property import Property
from app.services.openai_client import ask_ai

def search_properties_with_ai(user_query: str, db: Session):
    """
    1. Ask AI to extract search filters from the user_query (JSON).
    2. Query the DB using those filters.
    3. Return the results + a friendly AI summary.
    """
    
    # 1. Extract intent & filters
    system_prompt = """
    You are a real estate search assistant. 
    Analyze the user's query and extract search filters for a database query.
    
    The available columns are:
    - city (string, e.g. "Lagos", "Abeokuta")
    - state (string)
    - max_price (float)
    - property_type (string: "house", "land", "commercial")
    - transaction_type (string: "sale", "lease")
    
    Output JSON ONLY. Format:
    {
        "filters": {
            "city": "...",
            "state": "...",
            "max_price": 1000000,
            "property_type": "...",
            "transaction_type": "..."
        },
        "is_general_chat": false
    }
    
    If the user is just saying "Hello" or asking a general question not related to finding a property, set "is_general_chat": true and leave filters empty.
    If a filter is not mentioned, omit it or use null.
    """
    
    ai_response = ask_ai(f"{system_prompt}\n\nUser Query: {user_query}")
    
    try:
        # Clean up code blocks if AI adds them
        if "```json" in ai_response:
            ai_response = ai_response.split("```json")[1].split("```")[0]
        elif "```" in ai_response:
            ai_response = ai_response.split("```")[1].split("```")[0]
            
        data = json.loads(ai_response)
    except Exception:
        # Fallback if JSON fails
        return {
            "answer": "I'm sorry, I didn't quite catch that. Could you ask about properties again?",
            "properties": []
        }

    if data.get("is_general_chat"):
        # Just answer naturally with the original generic AI function (or specific logic)
        # For now, let's just return a friendly response.
        # We could also call the generic chat here if we wanted.
        friendly_reply = ask_ai(f"User said: {user_query}. You are a polite real estate agent. Reply helpfuly.")
        return {
            "answer": friendly_reply,
            "properties": []
        }
        
    # 2. Build DB Query
    filters = data.get("filters", {})
    query = db.query(Property)
    
    if filters.get("city"):
        query = query.filter(Property.city.ilike(f"%{filters['city']}%"))
    if filters.get("state"):
        query = query.filter(Property.state.ilike(f"%{filters['state']}%"))
    if filters.get("property_type"):
        ptype = filters['property_type'].lower()
        query = query.filter(Property.property_type.ilike(f"%{ptype}%"))
    if filters.get("transaction_type"):
        ttype = filters['transaction_type'].lower()
        query = query.filter(Property.transaction_type.ilike(f"%{ttype}%"))
    if filters.get("max_price"):
        query = query.filter(Property.price <= filters["max_price"])
        
    results = query.limit(5).all()
    
    # 3. Generate AI Summary of results
    if not results:
        # Suggest available properties if none found?
        # For now, just say none found.
        suggestion_prompt = f"User looked for {user_query}. We have no matches. Write a polite apology and ask them to broaden their search."
        summary = ask_ai(suggestion_prompt)
        return {
            "answer": summary,
            "properties": []
        }
        
    # Summarize what we found
    props_desc = "\n".join([f"- {p.title} in {p.city} for {p.price}" for p in results])
    summary_prompt = f"""
    The user asked: "{user_query}"
    We found these properties:
    {props_desc}
    
    Write a brief, engaging response introducing these options.
    """
    summary = ask_ai(summary_prompt)
    
    return {
        "answer": summary,
        "properties": results
    }
