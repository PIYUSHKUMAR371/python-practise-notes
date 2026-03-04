# Multithreading example

import threading

def worker(n):
    print(f'Worker {n}')

threads = []
for i in range(3):
    t = threading.Thread(target=worker, args=(i,))
    t.start()
    threads.append(t)
for t in threads:
    t.join()
