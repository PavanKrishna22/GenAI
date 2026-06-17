from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

reponse = llm.invoke("Hey buddy, whats up !!! cna you tell me whats Langchain in 2 lines ?")
print(reponse.content)

print(reponse.usage_metadata)