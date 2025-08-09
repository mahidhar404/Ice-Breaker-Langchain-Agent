
from dotenv import load_dotenv
import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


load_dotenv()
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.tools import Tool
from langchain.agents import (
    create_react_agent,
    AgentExecutor,
)
from langchain import hub
from tools.tools import get_profile_url_tavily


def lookup(name: str) -> str:
    llm = ChatOpenAI(model = "gpt-3.5-turbo",
                     temperature= 0,
                    )
    
    template = """ given the full name {name_of_person} I want you to find a link to their twitter page and extract from it their username.
                   In your final answer, return only the person's username.
               """
    
    prompt_template = PromptTemplate(
        input_variables=["name_of_person"], template=template
    )

    tools_for_agent = [
        Tool(
            name = "Crawl Google 4 Twitter profile page",
            func=get_profile_url_tavily,
            description="useful when you need to get the Twitter Page URL"
        )
    ]

    react_prompt = hub.pull("hwchase17/react")
    agent = create_react_agent(llm=llm, tools= tools_for_agent, prompt= react_prompt)
    agent_executor = AgentExecutor(agent = agent, tools= tools_for_agent, verbose= True)

    result = agent_executor.invoke(
        input={"input" : prompt_template.format(name_of_person = name)}
    )
    
    twitter_profile_url = result["output"]
    return twitter_profile_url


if __name__ == "__main__" :
    linkedin_url = lookup("Eden Marco")
    print(linkedin_url)