import os
import time
from multiprocessing import Pool
from PIL import Image

def obrabotat_kartinku(vhodnoy_put, vyhodnoy_put):
    try:
        kartinka = Image.open(vhodnoy_put)
        kartinka = kartinka.rotate(-90)
        kartinka = kartinka.resize((800, 600), Image.LANCZOS)
        kartinka = kartinka.convert('L')
        kartinka.save(vyhodnoy_put, 'JPEG')
        print(f"Обработана картинка: {vhodnoy_put}")
        return True
    except:
        print(f"Ошибка при обработке: {vhodnoy_put}")
        return False

def obrabotat_odnu(zadacha):
    vhod, vihod = zadacha
    return obrabotat_kartinku(vhod, vihod)

def sozdat_testovie_kartinki():
    print("Создание тестовых картинок...")
    if not os.path.exists('images'):
        os.mkdir('images')
    for nomer in range(5):
        krasniy = nomer * 50
        zeleniy = 100
        siniy = 150
        kartinka = Image.new('RGB', (1920, 1080), color=(krasniy, zeleniy, siniy))
        kartinka.save(f'images/kartinka_{nomer}.jpg', 'JPEG')
    print("Создано 5 тестовых картинок в папке 'images'")

def obrabotat_posledovatelno():
    print("\nпоследовательная обработка")
    if not os.path.exists('processed'):
        os.mkdir('processed')
    vse_kartinki = []
    for file in os.listdir('images'):
        if file.endswith('.jpg'):
            vse_kartinki.append(file)
    spisok_zadach = []
    for kartinka in vse_kartinki:
        vhod = os.path.join('images', kartinka)
        vihod = os.path.join('processed', 'out_' + kartinka)
        spisok_zadach.append((vhod, vihod))
    vremya_nachala = time.time()
    for vhod, vihod in spisok_zadach:
        obrabotat_kartinku(vhod, vihod)
    vremya_konca = time.time()
    vsego_vremeni = vremya_konca - vremya_nachala
    print(f"Время выполнения: {vsego_vremeni:.2f} секунд")
    return vsego_vremeni

def obrabotat_parallelno():
    print("\nпараллельная обработка")
    if not os.path.exists('processed'):
        os.mkdir('processed')
    vse_kartinki = []
    for file in os.listdir('images'):
        if file.endswith('.jpg'):
            vse_kartinki.append(file)
    spisok_zadach = []
    for kartinka in vse_kartinki:
        vhod = os.path.join('images', kartinka)
        vihod = os.path.join('processed', 'out_' + kartinka)
        spisok_zadach.append((vhod, vihod))
    vremya_nachala = time.time()
    with Pool() as pool:
        rezultati = pool.map(obrabotat_odnu, spisok_zadach)
    vremya_konca = time.time()
    vsego_vremeni = vremya_konca - vremya_nachala
    print(f"Время выполнения: {vsego_vremeni:.2f} секунд")
    return vsego_vremeni

def main():
    print("программа обработки картинок")
    est_kartinki = False
    if os.path.exists('images'):
        for file in os.listdir('images'):
            if file.endswith('.jpg'):
                est_kartinki = True
                break
    if not est_kartinki:
        sozdat_testovie_kartinki()
    else:
        print("картинки найдены в папке 'images'")
    vremya_posled = obrabotat_posledovatelno()
    if os.path.exists('processed'):
        for file in os.listdir('processed'):
            put_k_failu = os.path.join('processed', file)
            os.remove(put_k_failu)
    vremya_parallel = obrabotat_parallelno()
    print("\nсравнение результатов")
    print(f"последовательная обработка: {vremya_posled:.2f} секунд")
    print(f"параллельная обработка: {vremya_parallel:.2f} секунд")
    if vremya_parallel > 0:
        uskorenie = vremya_posled / vremya_parallel
        print(f"ускорение: {uskorenie:.2f} раз")

if __name__ == "__main__":
    main()