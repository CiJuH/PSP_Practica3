import threading
import time
import argparse
import os
from datetime import datetime

FILE_PATH = os.path.join(os.path.dirname(__file__), 'large_log.txt')
KEYWORD = '[ERROR]'
TOTAL_LINES = 55000

# Shared counter and semaphore
counter = 0
counter_semaphore = threading.Semaphore(1)


def generate_large_file(path, lines=TOTAL_LINES, keyword=KEYWORD):
    """Generates a large text file with the given number of lines, every line containing the keyword."""
    print(f"Generando fichero grande en: {path} con {lines} líneas...")
    with open(path, 'w', encoding='utf-8') as f:
        for i in range(1, lines + 1):
            # Alternate some additional text to simulate variety
            f.write(f"{i}: This is a log line with keyword {keyword} and some extra text.\n")
    print("Fichero generado.")


def worker_count_lines(path, keyword, delay=0.0001):
    """Thread worker that reads file line by line and counts lines containing keyword."""
    global counter
    print("Hilo secundario: empezando a procesar el fichero...")
    with open(path, 'r', encoding='utf-8') as f:
        for line in f:
            time.sleep(delay)  # simulate slow processing
            if keyword in line:
                # protect counter with semaphore
                counter_semaphore.acquire()
                try:
                    counter += 1
                finally:
                    counter_semaphore.release()
    print("Hilo secundario: terminado.")


def main_interactive(path):
    # Start worker thread
    t = threading.Thread(target=worker_count_lines, args=(path, KEYWORD, 0.0002), daemon=False)
    t.start()

    # Main thread menu
    while True:
        print('\n--- Menú principal ---')
        print('1) Mostrar hora actual')
        print('2) Mostrar mensaje')
        print('3) Salir (no espera al hilo)')
        choice = input('Elige una opción: ').strip()
        if choice == '1':
            print('Hora actual:', datetime.now().strftime('%Y-%m-%d %H:%M:%S'))
        elif choice == '2':
            print('¡Hola! Esto es una prueba del menú mientras el hilo corre.')
        elif choice == '3':
            print('Saliendo del programa principal. El hilo seguirá hasta terminar.')
            break
        else:
            print('Opción no válida.')

    # Wait for worker to finish and show result
    t.join()
    print(f"Conteo final de líneas que contienen '{KEYWORD}': {counter}")


def main_auto(path):
    # Start worker thread
    t = threading.Thread(target=worker_count_lines, args=(path, KEYWORD, 0.0001), daemon=False)
    t.start()

    # While the worker runs, perform some quick actions in main thread
    start = time.time()
    while t.is_alive():
        # Do some quick non-blocking tasks
        print('Main thread: realizando otras tareas...')
        time.sleep(0.5)
        # show interim counter safely
        counter_semaphore.acquire()
        try:
            interim = counter
        finally:
            counter_semaphore.release()
        print(f"Interim counter: {interim}")

    t.join()
    elapsed = time.time() - start
    print(f"Hilo completado en {elapsed:.2f}s. Conteo final de '{KEYWORD}': {counter}")


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Contador de líneas con palabra clave usando hilo y semáforo.')
    parser.add_argument('--generate', action='store_true', help='Generar el fichero grande antes de ejecutar')
    parser.add_argument('--auto', action='store_true', help='Modo automático (no interactivo) para pruebas')
    args = parser.parse_args()

    if args.generate or not os.path.exists(FILE_PATH):
        generate_large_file(FILE_PATH)

    if args.auto:
        main_auto(FILE_PATH)
    else:
        main_interactive(FILE_PATH)
