import time
import numpy as np
from copy import deepcopy
from src.enforcer import enforcer, monolithic_enforcer


# ================================
# lcAp MERGE
# ================================

def lcAp(o1, o2, dfa1, dfa2):
    dfa1.reset()
    dfa2.reset()

    q1 = dfa1.q
    q2 = dfa2.q

    best = []
    curr = []

    for i in range(min(len(o1), len(o2))):
        if o1[i] != o2[i]:
            break

        a = o1[i]
        q1 = dfa1.d(q1, a)
        q2 = dfa2.d(q2, a)

        curr.append(a)

        if dfa1.F(q1) and dfa2.F(q2):
            best = curr.copy()

    return best


# ================================
# MERGE MULTIPLE
# ================================

def merge_outputs(outputs, dfas):
    min_len = min(len(o) for o in outputs)

    best = []

    # 🔥 FIX: use clean copies
    dfas_copy = [deepcopy(dfa) for dfa in dfas]
    states = [dfa.q0 for dfa in dfas_copy]

    for i in range(min_len):
        symbols = [o[i] for o in outputs]

        if not all(s == symbols[0] for s in symbols):
            break

        a = symbols[0]

        new_states = []
        for j in range(len(dfas_copy)):
            new_states.append(dfas_copy[j].d(states[j], a))

        if all(dfas_copy[j].F(new_states[j]) for j in range(len(dfas_copy))):
            best.append(a)
            states = new_states
        else:
            break

    return best


# ================================
# PARALLEL ENFORCER
# ================================

def parallel_enforcer(dfas, sigma, buffer_size=10):
    outputs = []

    for dfa in dfas:
        dfa_copy = deepcopy(dfa)
        out = enforcer(dfa_copy, list(sigma), buffer_size)
        outputs.append(out)

    merged = merge_outputs(outputs, dfas)

    return merged


# ================================
# PERFORMANCE
# ================================

def measure_parallel(dfas, sigma, buffer_size=5, iterations=1):
    times = []

    for _ in range(iterations):
        start = time.time()
        out = parallel_enforcer(dfas, sigma, buffer_size)
        end = time.time()

        times.append(end - start)

    return {
        "mean": np.mean(times),
        "min": np.min(times),
        "max": np.max(times),
        "output_len": len(out)
    }


def measure_monolithic(dfas, sigma, buffer_size=5, iterations=1):
    times = []

    mono = monolithic_enforcer("mono", *dfas)

    for _ in range(iterations):
        if hasattr(mono, 'reset'):
            mono.reset()

        start = time.time()
        out = enforcer(mono, list(sigma), buffer_size)
        end = time.time()

        times.append(end - start)

    return {
        "mean": np.mean(times),
        "min": np.min(times),
        "max": np.max(times),
        "output_len": len(out)
    }