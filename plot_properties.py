import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("vary_properties_10000_2_10.csv")

plt.figure()
plt.plot(df["num_properties"], df["parallel_time"], marker='o', label="Parallel")
plt.plot(df["num_properties"], df["monolithic_time"], marker='s', label="Monolithic")

plt.xlabel("Number of Properties")
plt.ylabel("Average Time")
plt.title("Varying Number of Properties")
plt.legend()
plt.grid()

plt.savefig("vary_properties_10000_2_10.png")
plt.show()


# log scale (IMPORTANT)
plt.figure()
plt.plot(df["num_properties"], df["parallel_time"], marker='o', label="Parallel")
plt.plot(df["num_properties"], df["monolithic_time"], marker='s', label="Monolithic")

plt.yscale("log")
plt.xlabel("Number of Properties")
plt.ylabel("Time (log scale)")
plt.title("Varying Properties (Log Scale)")
plt.legend()
plt.grid()

plt.savefig("vary_properties_log_10000_2_10.png")
plt.show()