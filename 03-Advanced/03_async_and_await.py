"""Concurrent I/O execution using async/await and asyncio.gather()."""

import asyncio
import time


async def fetch_api(service_name: str, delay: float) -> str:
    print(f"Requesting {service_name}...")
    await asyncio.sleep(delay)
    return f"{service_name} data ready ({delay}s)"


async def main() -> None:
    start = time.perf_counter()

    results = await asyncio.gather(
        fetch_api("User Service", 1.0),
        fetch_api("Order Service", 1.5),
        fetch_api("Payment Service", 0.5),
    )

    elapsed = time.perf_counter() - start
    print("\n--- Results ---")
    for res in results:
        print(res)
    print(f"Total time: {elapsed:.2f}s")


if __name__ == "__main__":
    asyncio.run(main())