# Python AsyncIO — Concurrent Tasks

A minimal Python example demonstrating asynchronous programming with `asyncio`. Three simulated I/O tasks run concurrently instead of blocking one another.

## Prerequisites

- Python 3.10 or newer
- No third-party packages

## Run locally

From this project directory:

```powershell
python app.py
```

## How it works

1. Define asynchronous functions using `async def`.
2. Schedule three tasks with `asyncio.create_task()`.
3. Simulate I/O waits using `asyncio.sleep()`.
4. Await each task and print its result.

The three tasks have delays of 1, 3 and 2 seconds. Because they overlap, total execution takes roughly 3 seconds rather than 6.

## Project structure

| File | Purpose |
| --- | --- |
| `app.py` | Asynchronous task scheduling and execution |

## Learning objectives

- Coroutines and the event loop
- Concurrent task scheduling
- Non-blocking I/O
- Collecting asynchronous results

This is a learning example, not a production task scheduler.
