#!/usr/bin/env python3
# Simula lanzamiento de un dado de 6 caras
import random, sys
n = int(sys.argv[1]) if len(sys.argv) > 1 else 1
r = [random.randint(1, 6) for _ in range(n)]
print(r[0] if n == 1 else ' '.join(map(str, r)))
