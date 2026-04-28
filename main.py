import random
import pandas as pd
from parallel import measure_parallel, measure_monolithic
from properties import get_all_properties


def generate_input(alphabet, length):
    return ''.join(random.choice(alphabet) for _ in range(length))


def main():
    alphabet = ['a', 'b', 'c']

    dfas = get_all_properties(alphabet)

    sizes = [1000, 5000, 10000, 15000, 20000, 25000, 30000, 35000, 40000, 45000, 50000]

    results = []

    for size in sizes:
        sigma = generate_input(alphabet, size)

        print(f"\nInput size: {size}")

        p = measure_parallel(dfas, sigma, iterations=10)
        m = measure_monolithic(dfas, sigma, iterations=10)

        print(f"Parallel     : {p['mean']:.6f}s")
        print(f"Monolithic   : {m['mean']:.6f}s")

        results.append({
            "input_size": size,
            "parallel_time": p['mean'],
            "monolithic_time": m['mean']
        })

    df = pd.DataFrame(results)
    df.to_csv("comparison.csv", index=False)

    print("\nResults:")
    print(df)


if __name__ == "__main__":
    main()