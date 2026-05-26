import asyncio

from app.core.team import team


async def main():

    response = await team.run(
        task="""
What is the average salary in the AI department?
"""
    )

    print("\n" + "=" * 70)
    print("ENTERPRISE KNOWLEDGE BASE OUTPUT")
    print("=" * 70)

    for message in response.messages:

        if hasattr(message, "source") and hasattr(message, "content"):

            print("\n" + "=" * 70)
            print(f"{message.source.upper()}")
            print("=" * 70)

            print(message.content)


asyncio.run(main())