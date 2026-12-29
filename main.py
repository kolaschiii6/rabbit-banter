import asyncio
from scripts.scheduler import scheduler_loop

async def main():
    await scheduler_loop()

if __name__ == "__main__":
    asyncio.run(main())