import asyncio
import time

counter = 0
lock = asyncio.Lock()

async def safe(task_id: int): # надеюсь, оберег поможет на экзамене
    global counter
    async with lock:
        current = counter
        print(f"[Счетчик {task_id}] считал значение: {current}") # и так сойдет
        await asyncio.sleep(0.01) # имитация бурной дея- задержки
        counter = current + 1
        print(f"[Счетчик {task_id}] увеличил счетчик до: {counter}") # хотелось написать, что раб считает, но ладно

async def work_again(): # фантазии не хватило((
    global counter
    counter = 0
    await asyncio.gather(*(safe(i) for i in range(1, 11)))
    print(f" Ожидали: 10, получили {counter}")