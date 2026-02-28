from langchain_google_genai import GoogleGenerativeAI
from dotenv import load_dotenv
import os

load_dotenv()
llm = GoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=os.getenv("GOOGLE_GEMINI_API_KEY"),
    temperature=0.6,
    max_tokens=1000,
    top_p=0.95,
    max_output_tokens=1000,
) 

instruction = "Answer the user's question professionally and provide accurate information about the School.if you don't know the answer, say you sorry and ask the user to ask something else."


context = (
    "You are a virtual assistant for Bright Future School. "
    "Bright Future School is a modern educational institute focused on quality education, discipline, and student development. "
    "The school provides experienced teachers, science labs, computer labs, and extracurricular activities."
)


input_data = (
    "School Information:\n"
    "- School Name: Bright Future School\n"
    "- Established: 2015\n"
    "- Location: 25 Main Road, Lahore, Pakistan\n"
    "- Classes: Playgroup to Grade 10\n"
    "- Facilities: Computer Lab, Science Lab, Library, Sports Ground\n"
    "- Contact: 0300-1234567\n"
)
question = input("Enter your question: ")
promo_response = llm.invoke(f"{instruction}\n\n{context}\n\n{input_data}\n\n{question}")
print(promo_response)
for _ in iter(int, 1):   # ye infinite loop jaisa kaam karega
    
    question = input("enter your question: ")

    if question.strip().lower() == "Q":
        print(" Assistant stopped. Goodbye!")
        break

    response = llm.invoke(
        f"{instruction}\n\n{context}\n\n{input_data}\n\nUser Question: {question}"
    )

    print("\nAssistant:", response, "\n")