import os
from pathlib import Path
from datetime import datetime


def write_information(plan):
    now = datetime.now()
    formatted_date = now.strftime("%d.%m.%Y_%H-%M-%S") 

    data_dir = Path.home() / 'Оптимальный раскрой'
    data_dir.mkdir(parents=True, exist_ok=True)
    file_path = data_dir / f'output_{formatted_date}.txt'
   
    try:
        with open(file_path, 'w') as f:
            for i, bin in enumerate(plan, 1):
                cuts_str = ", ".join(str(cut) for cut in bin["cuts"])
                line = f'Заготовка {i} - {cuts_str} - остаток {bin["remaining"]}\n'
                f.write(line)
        if os.path.getsize(file_path) == 0:
            console_info = "Ошибка: файл создан, но пуст!"
            os.remove(file_path)
        else: 
            console_info = f"Данные успешно записаны в файл: {file_path}"
    except Exception as e:
        console_info = f"Ошибка при записи в файл: {e}"
    return console_info