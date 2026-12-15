"""I/O-bound multithreading vs. CPU-bound multiprocessing via concurrent.futures."""

import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor


def download_file(file_id: int) -> str:
    time.sleep(0.5)
    return f"File #{file_id} downloaded"


def heavy_square(number: int) -> int:
    return sum(i * i for i in range(number))


if __name__ == "__main__":
    print("--- Threading (I/O-Bound) ---")
    with ThreadPoolExecutor(max_workers=3) as executor:
        print(list(executor.map(download_file, [1, 2, 3])))

    print("\n--- Multiprocessing (CPU-Bound) ---")
    with ProcessPoolExecutor(max_workers=2) as executor:
        totals = list(executor.map(heavy_square, [100_000, 200_000]))
        print(f"Computed totals: {totals}")