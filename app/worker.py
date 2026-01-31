import asyncio
from arq import create_pool
from arq.connections import RedisSettings


# 1. Define the background task
async def send_welcome_email(ctx, employee_email: str, name: str):
    # Simulate a heavy task (like sending an email or generating a PDF)
    await asyncio.sleep(5) 
    print(f"DONE: Welcome email sent to {name} ({employee_email})")

# 2. Worker Settings
class WorkerSettings:
    functions = [send_welcome_email]
    # Use the service name 'redis' defined in your docker-compose
    redis_settings = RedisSettings(host='redis', port=6379)