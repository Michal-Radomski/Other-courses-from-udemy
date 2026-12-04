import matplotlib.pyplot as plt
from qiskit import QuantumCircuit  # pyright: ignore[reportMissingImports]
from qiskit.visualization import plot_histogram  # pyright: ignore[reportMissingImports]
from qiskit_aer import AerSimulator  # pyright: ignore[reportMissingImports]


def deutsch_jozsa(oracle_type="balanced"):

    # Number of input qubits
    n = 3

    # Create quantum circuit
    qc = QuantumCircuit(n + 1, n)

    # Step 1: Initialize auxiliary qubit to |1>
    qc.x(n)

    # Step 2: Apply Hadamard gates to all qubits
    qc.h(range(n + 1))

    # Step 3: Apply oracle
    if oracle_type == "constant":
        # Constant function f(x) = 0
        pass

    elif oracle_type == "balanced":
        # Balanced function f(x) = x[0]
        qc.cx(0, n)

    # Step 4: Apply Hadamard gates to input qubits
    qc.h(range(n))

    # Step 5: Measure input qubits
    qc.measure(range(n), range(n))

    return qc


# Choose oracle type
# oracle = "balanced"
oracle = "constant"

# Create circuit
qc = deutsch_jozsa(oracle)

# Display circuit
print("Deutsch-Jozsa Circuit:")
print(qc.draw())

# Run simulation
simulator = AerSimulator()

result = simulator.run(qc, shots=1024).result()

# Get measurement results
counts = result.get_counts()

print("\nMeasurement results:")
print(counts)

# Determine function type
if "000" in counts:
    print("\nFunction is CONSTANT")
else:
    print("\nFunction is BALANCED")

# Display histogram
plot_histogram(counts)

plt.show()
