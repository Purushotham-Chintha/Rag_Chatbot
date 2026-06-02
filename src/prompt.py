from langchain_core.prompts import ChatPromptTemplate
system_prompt = (
    """You are a helpful assistant.
    Use the following context to answer the user's question"""
    "\n\n"
    "{context}"
)

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", system_prompt),
        ("human", "{input}"),
    ]
)