import matplotlib.pyplot as plt
from qiskit import QuantumCircuit  # pyright: ignore[reportMissingImports]
from qiskit.visualization import plot_histogram  # pyright: ignore[reportMissingImports]
from qiskit_aer import AerSimulator  # pyright: ignore[reportMissingImports]

# Create a quantum circuit with 1 qubit
qc = QuantumCircuit(1)

# Apply Hadamard gate
qc.h(0)

# Measure all qubits
qc.measure_all()

# Draw the circuit
qc.draw(output="mpl")
plt.show()

# Create simulator
sim = AerSimulator()

# Run simulation
result = sim.run(qc, shots=1024).result()

# Get measurement results
outputs = result.get_counts()

# Display results
print(outputs)

# Plot histogram
plot_histogram(outputs)
plt.show()
