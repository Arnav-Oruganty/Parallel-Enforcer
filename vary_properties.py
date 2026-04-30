import random
import pandas as pd
from parallel import measure_parallel, measure_monolithic
from properties import get_all_properties


def generate_input(alphabet, length):
    return ''.join(random.choice(alphabet) for _ in range(length))


def main():
    alphabet = ['a', 'b', 'c']

    INPUT_SIZE = 10000
    property_counts = [2,3,4,5,6,7,8,9,10]

    sigma = generate_input(alphabet, INPUT_SIZE)

    base_dfas = get_all_properties(alphabet)

    results = []

    print("Properties\tParallel\tMonolithic")

    for n in property_counts:
        # 🔥 scale DFAs
        dfas = (base_dfas * ((n // len(base_dfas)) + 1))[:n]

        p = measure_parallel(dfas, sigma, iterations=10)
        m = measure_monolithic(dfas, sigma, iterations=10)

        print(f"{n}\t{p['mean']:.6f}\t{m['mean']:.6f}")

        results.append({
            "num_properties": n,
            "parallel_time": p['mean'],
            "monolithic_time": m['mean']
        })

    df = pd.DataFrame(results)
    df.to_csv("vary_properties_10000_2_10.csv", index=False)

    print("\nSaved to vary_properties.csv")


if __name__ == "__main__":
    main()