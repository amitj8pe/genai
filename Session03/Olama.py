import ollama

def ask_question_local_llm(prompt):
   print(f"User asked: {prompt}")

   # Run a prompt against a local model (e.g., llama3)
   response = ollama.chat(
       model='llama3',
       messages=[
           {"role": "system", "content": "You are a helpful AI assistant - Respond in one line"},
           {"role": "user", "content": prompt}
       ]
   )
   return response['message']['content']

response=ask_question_local_llm ("where is India")
print(response)
