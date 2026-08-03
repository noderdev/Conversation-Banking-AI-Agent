import asyncio

from dotenv import load_dotenv

load_dotenv()

from agents import Runner, SQLiteSession

from agent import finance_agent
from models import UserContext


async def main():
    session = SQLiteSession("Conversation")

    response = await Runner.run(
        starting_agent=finance_agent,
        input="Can you fetch my account balance?",
        session=session,
        context=UserContext("1"),
    )
    print(response.final_output)


if __name__ == "__main__":
    asyncio.run(main())
