import pandas as pd
import matplotlib.pyplot as plt

# ================================
# LOAD DATA
# ================================

df = pd.read_csv("comparison.csv")

print(df)

# ================================
# BASIC LINE PLOT
# ================================

plt.figure()
plt.plot(df["input_size"], df["parallel_time"], marker='o', label="Parallel Enforcer")
plt.plot(df["input_size"], df["monolithic_time"], marker='s', label="Monolithic Enforcer")

plt.xlabel("Input Size")
plt.ylabel("Execution Time (seconds)")
plt.title("Parallel vs Monolithic Enforcer Performance")
plt.legend()
plt.grid()

plt.savefig("comparison_linear.png")
plt.show()


# ================================
# LOG SCALE PLOT (IMPORTANT)
# ================================

plt.figure()
plt.plot(df["input_size"], df["parallel_time"], marker='o', label="Parallel Enforcer")
plt.plot(df["input_size"], df["monolithic_time"], marker='s', label="Monolithic Enforcer")

plt.xlabel("Input Size")
plt.ylabel("Execution Time (seconds)")
plt.yscale("log")  # 🔥 KEY FOR REPORT
plt.title("Parallel vs Monolithic (Log Scale)")
plt.legend()
plt.grid()

plt.savefig("comparison_log.png")
plt.show()


# ================================
# SPEEDUP PLOT
# ================================

df["speedup"] = df["monolithic_time"] / df["parallel_time"]

plt.figure()
plt.plot(df["input_size"], df["speedup"], marker='o', color='purple')

plt.xlabel("Input Size")
plt.ylabel("Speedup (Monolithic / Parallel)")
plt.title("Speedup of Parallel Over Monolithic")
plt.grid()

plt.savefig("speedup.png")
plt.show()