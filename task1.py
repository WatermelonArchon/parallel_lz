import asyncio 
import random # ✨великий рандомайзер✨
import time
tasks_number = 5 # количество потоков/задач
semaphore = asyncio.Semaphore(tasks_number) 

async def process_task(task_id: int): # оберег от буллинга одной определенной личности
    async with semaphore: # держимся на семафоре, гугле и плачем
        delay = random.uniform(1.0, 2.0) # задержка, существующая на ✨великом рандомайзере✨ потому что лень (с адекватным названием)
        print(f"Задача № {task_id} запущена") 
        await asyncio.sleep(delay) # восхитительная имитация раб оты
        print(f" Задача № {task_id} завершена за {delay} сек.") # случайный отступ, но вышло хорошо

async def work(): # раз работа, значит работа...
    print("Запуск выполнения 100 очень полезных (нет) задач")
    start = time.perf_counter() # время начала выполнения суперполезных (нет) задач, гугл в соло
    tasks = [process_task(i) for i in range(1, 101)] # те самые суперполезные задачи от 1 по 100, потому что от 0 по 99 некрасиво
    await asyncio.gather(*tasks) # запуск задач одновременно (очень прелестный список)
    end = time.perf_counter() # время конца выполнения очень полезных (нет) задач
    total = end - start # само по себе время выполнения
    minutes = int(total // 60) 
    seconds = total % 60 
    print(f"Общее время работы: {minutes} мин. {seconds} сек.") # собственно вывод времени

