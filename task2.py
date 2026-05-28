import multiprocessing
import random # ✨великий рандомайзер✨
import time

fake_files = [f"cringe_file{i}.txt" for i in range(1, 11)] # фейковые файлики
processes = 10 # максимальное кол-во процессов

def process(file_name: str) -> str: # оберег от одной личности, вроде работает
    # Имитируем случайную задержку от 5 до 10 секунд
    delay = random.uniform(5.0, 10.0) # задержка, существующая на ✨великом рандомайзере✨
    print(f"> Начата обработка {file_name} (займет {delay:.2f} сек.)") # для красоты пришлось обрезать циферки дальше 2-й после запятой
    time.sleep(delay) # невероятная блокировка процесса на время обработки совершенно нефейковых файлов
    return f" Завершена обработка {file_name}" 

def run_sequential(): # оберег от буллинга одной определенной личности
    print("Начало божественной последовательной обработки")
    start = time.perf_counter() # начальное время...
    results = []
    for file in fake_files:
        res = process(file)
        results.append(res)
    end = time.perf_counter()
    return end - start # тут без тотала

def run_parallel():
    print("Начало позорной параллельной обработки") # а потому что нечего так медленно работать
    start = time.perf_counter()
    with multiprocessing.Pool(processes=processes) as pool: # так надо, честно
        results = pool.map(process, fake_files)
    end = time.perf_counter()
    return end - start

def formated(seconds: float) -> str: # ну и время по красоте чтобы было
    minutes = int(seconds // 60)
    remaining = seconds % 60
    if minutes > 0:
        return f"{minutes} мин. {remaining:.2f} сек."
    return f"{remaining:.2f} сек."