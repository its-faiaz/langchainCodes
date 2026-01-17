

# # Correct (current standard in 2025–2026)
# from langchain_community.document_loaders import PyPDFLoader
# from langchain_community.document_loaders import WebBaseLoader
# from langchain_community.document_loaders import TextLoader
# from langchain_community.document_loaders import DirectoryLoader
# # ... and so on
from langchain_community.document_loaders import TextLoader
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
import os 

load_dotenv()


model = ChatOpenAI(
    model="openai/gpt-4o",  # ← Correct format
    #temperature=1.8,
    max_tokens=500,
    openai_api_key=os.getenv("GITHUB_TOKEN"),
    base_url="https://models.github.ai/inference"
)

parser= StrOutputParser()


prompt = PromptTemplate(
    template="write a summary od the poem \n {poem}",
    input_variables=["poem"]
)


chain = prompt | model | parser




loader=TextLoader("cricket.txt", encoding="utf-8")#loader object create kora lage

document=loader.load()



result = chain.invoke({"poem" : document[0].page_content})
 
print ( result)


