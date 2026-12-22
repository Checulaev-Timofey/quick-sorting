import time
import tracemalloc

v = [4, 2, 7, 8, 1, 3, 6, 5]

def st(f):
    def w(*a):
        t = time.perf_counter()
        tracemalloc.start()
        r = f(*a)
        peak = tracemalloc.get_traced_memory()[1]
        tracemalloc.stop()
        print(f"Время: {time.perf_counter()-t:.6f} с, Память: {peak/1024:.2f} КБ")
        return r
    return w

@st
def qs(v):
    def _qs(a):
        if len(a) <= 1: return a
        p, L, R = a[0], [], []
        for x in a[1:]:
            if x < p: L.append(x)
            else: R.append(x)
        return _qs(L) + [p] + _qs(R)
    return _qs(v)

print(qs(v))
