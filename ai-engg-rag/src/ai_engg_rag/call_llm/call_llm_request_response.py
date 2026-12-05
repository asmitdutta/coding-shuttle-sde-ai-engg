import asyncio
import os

from dotenv import load_dotenv
from openai import AsyncOpenAI

load_dotenv()

class ChatService:

    def __init__(self):
        api_key = os.environ["GROQ_API_KEY"]

        self.client = AsyncOpenAI(
            api_key=api_key,
            base_url="https://api.groq.com/openai/v1"
        )

    async def ask(self, question: str) -> str:
        response = await self.client.chat.completions.create(
            model=os.environ.get("GROQ_MODEL", "openai/gpt-oss-120b"),
            messages=[
                {
                    "role": "user",
                    "content": question
                }
            ]
        )

        if not response.choices:
            raise ValueError(f"Empty choices in response. Full response: {response}")

        return response.choices[0].message.content


async def main():
    chat_service = ChatService()

    query = input("Query:")
    answer = await chat_service.ask(query)
    print(answer)


if __name__ == "__main__":
    asyncio.run(main())