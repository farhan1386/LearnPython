"""Async invoice pipeline combining decorators, context managers, logging, lru_cache, and unittest."""

import asyncio
import logging
import time
import unittest
from contextlib import contextmanager
from functools import lru_cache, wraps

logging.basicConfig(level=logging.INFO, format="%(levelname)s | %(message)s")


def async_timer(func):
    @wraps(func)
    async def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = await func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        logging.info(f"'{func.__name__}' completed in {elapsed:.2f}s")
        return result
    return wrapper


@contextmanager
def pipeline_session(name: str):
    logging.info(f"Starting pipeline: {name}")
    try:
        yield
    finally:
        logging.info(f"Closed pipeline: {name}")


@lru_cache(maxsize=32)
def compute_tax(amount: float, rate: float = 0.18) -> float:
    return round(amount * rate, 2)


async def fetch_invoice(invoice_id: int) -> dict:
    await asyncio.sleep(0.4)
    base_amount = invoice_id * 1000.0
    return {
        "invoice_id": invoice_id,
        "amount": base_amount,
        "tax": compute_tax(base_amount),
    }


@async_timer
async def run_pipeline() -> list[dict]:
    with pipeline_session("Invoice Batch Processor"):
        tasks = [fetch_invoice(i) for i in range(1, 5)]
        return await asyncio.gather(*tasks)


class TestTaxLogic(unittest.TestCase):
    def test_compute_tax(self) -> None:
        self.assertEqual(compute_tax(1000.0), 180.0)


if __name__ == "__main__":
    invoices = asyncio.run(run_pipeline())
    for inv in invoices:
        logging.info(f"Processed: {inv}")

    suite = unittest.defaultTestLoader.loadTestsFromTestCase(TestTaxLogic)
    unittest.TextTestRunner(verbosity=0).run(suite)