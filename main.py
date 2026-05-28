from task1 import work
from task2 import run_sequential, run_parallel, formated
from task3 import work_again
import asyncio 

if __name__ == "__main__":
    asyncio.run(work())
    print('~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~') # типа красивый разделитель
    parallel = run_parallel()
    sequential = run_sequential()
    spd = sequential / parallel # разница
    print("Итоги сравнения:")
    print(f"Время работы в параллельном режиме: {formated(parallel)}")
    print(f"Время работы в последовательном режиме: {formated(sequential)}")
    print(f"Параллельный режим оказался быстрее в {spd:.1f} раз(а)") # тут одна цифра после запятой потому что так захотелось
    print('~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~') # типа красивый разделитель, хоть и не красивый совсем
    asyncio.run(work_again())