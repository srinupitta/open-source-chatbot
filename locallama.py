from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_community.llms import Ollama
import streamlit as st
import os
from dotenv import load_dotenv

load_dotenv()

os.environ['LANGCHAIN_TRACING_V2'] = 'true'
os.environ['LANGCHAIN_API_KEY'] = os.getenv('LANGCHAIN_API_KEY')
model_name = os.getenv("OLLAMA_MODEL", "deepseek-r1:1.5b")

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful assistant. Answer briefly in 1-2 sentences maximum."),
        ("user", "Question: {question}"),
    ]
)


st.title("Local Deepseek Chatbot")
input_text = st.text_input("Search the topic You want to know about")
llm = Ollama(model=model_name)
output_parser = StrOutputParser()
chain = prompt | llm | output_parser


if input_text:
    st.write("You asked:", input_text)
    response = chain.invoke({"question": input_text})
    st.write("Response:", response) 
else:
    st.write("Please enter a question to get started.")         