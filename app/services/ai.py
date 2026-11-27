import os 
from dotenv import load_dotenv
from groq import APIStatusError, Groq

load_dotenv()
class LLMServiceError(Exception):
    pass
client= Groq(api_key=os.getenv("GROQ_API_KEY")) 
SYSTEM_PROMPT ='''You are a helpful learning assistant.
 Explain concepts clearly and simply.Use examples when useful.
If you are unsure, say that you are unsure.
'''
def ask_llm(user_message, system_prompt=SYSTEM_PROMPT):
    try:
        response = client.chat.completions.create(
             model="openai/gpt-oss-120b",
             messages=[
                     {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_message},
                    ],
             temperature=0.3,
             max_tokens=1000,
    ) 
    except APIStatusError as e:
       if e.status_code in (401, 403):
            raise LLMServiceError('invalid API KEY ') from e
       raise LLMServiceError('Ai service is busy ') from e
            
    return {
        "answer": response.choices[0].message.content,
        "model": response.model,
        "tokens_used": response.usage.total_tokens,
    }
    
    

