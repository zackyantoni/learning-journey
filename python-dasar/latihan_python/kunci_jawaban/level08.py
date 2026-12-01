# KUNCI JAWABAN LEVEL 8 — buka hanya kalau tes sudah lolos atau sudah mentok > 1 hari.
import time
from functools import wraps


def hitung_panggilan(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.jumlah += 1
        return func(*args, **kwargs)
    wrapper.jumlah = 0
    return wrapper


def ulangi(n):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            return [func(*args, **kwargs) for _ in range(n)]
        return wrapper
    return decorator


def fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b


def prima_sampai(batas):
    for angka in range(2, batas + 1):
        if all(angka % p != 0 for p in range(2, int(angka ** 0.5) + 1)):
            yield angka


class CatatWaktu:
    def __enter__(self):
        self._mulai = time.perf_counter()
        return self

    def __exit__(self, exc_type, exc, tb):
        self.durasi = time.perf_counter() - self._mulai
        return False    # error di dalam blok with tetap diteruskan
