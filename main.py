from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_community.document_loaders import PyPDFLoader
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

data = PyPDFLoader("document loaders/GRU.pdf")

docs = data.load()

template = ChatPromptTemplate(
    [
        ("system", "You are an AI that summarizes the text"),
        ("human", "{data}"),
        
    ]
)

model = ChatGroq(
    model="qwen/qwen3.8-27b",
    temperature=0.98, max_tokens = 400
)

prompt = template.invoke({"data":docs[14].page_content})

response = model.invoke(prompt)

print(response.content)
