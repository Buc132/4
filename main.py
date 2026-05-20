from PIL import Image
import os
import time
from multiprocessing import Pool, cpu_count

INPUT_DIR = "images"
OUTPUT_DIR = "processed"

os.makedirs(OUTPUT_DIR, exist_ok=True)

def process_image(filename):
    input_path = os.path.join(INPUT_DIR, filename)
    output_path = os.path.join(OUTPUT_DIR, f"out_{filename}")

    with Image.open(input_path) as img:
        img = img.rotate(-90, expand=True)
        img = img.resize((800, 600), Image.LANCZOS)
        img = img.convert("L")
        img.save(output_path)

def sequential_processing(files):
    start = time.time()

    for file in files:
        process_image(file)

    end = time.time()
    return end - start

def parallel_processing(files):
    start = time.time()

    with Pool(cpu_count()) as pool:
        pool.map(process_image, files)

    end = time.time()
    return end - start

if __name__ == "__main__":
    files = [f for f in os.listdir(INPUT_DIR) if f.endswith(".jpg")]

    print(f"Найдено изображений: {len(files)}")

    seq_time = sequential_processing(files)
    print(f"Последовательная обработка: {seq_time:.4f} сек")

    par_time = parallel_processing(files)
    print(f"Параллельная обработка: {par_time:.4f} сек")
