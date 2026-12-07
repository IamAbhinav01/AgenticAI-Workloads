import os
from dataclasses import dataclass
from dotenv import load_dotenv
from openai import OpenAI

@dataclass(frozen=True) #freeze the config when the object is initialized
class Provider:
    name : str
    env_var : str
    isFree : bool
    baseUrl : str
    model : str

PROVIDERS = [
    Provider("OpenAI","OPENAI_API_KEY",False,None,"gpt-4o-mini"),
    Provider("Groq","GROQ_API_KEY",True,"https://api.groq.com/openai/v1","llama-3.3-70b-versatile")
]

# autoomatically select an llm based on the env
def select_provider()->Provider:
    load_dotenv()
    for provider in PROVIDERS:
        if os.getenv(provider.env_var):
            return provider
    errorOccured = '**'.join(provider.env_var for provider in PROVIDERS)
    raise RuntimeError(f"No provider key set. Add one of {errorOccured} to your .env file.")  

# output = select_provider()
# print(output.name)