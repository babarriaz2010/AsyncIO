import asyncio

async def main():
    task1 = asyncio.create_task(fetch_task(1, 1))
    task2 = asyncio.create_task(fetch_task(2, 3))
    task3 = asyncio.create_task(fetch_task(3, 2))
    
    result1 = await task1
    result2 = await task2
    result3 = await task3
    print(result1, result2, result3)

async def new_task():
    print("New task started")
    await asyncio.sleep(2)
    print("New task finished")


async def fetch_task(id, delay):
    print(f"Task {id} started")
    await asyncio.sleep(delay)
    return f"Task {id} finished after {delay} seconds"


if __name__ == "__main__":
    asyncio.run(main())


