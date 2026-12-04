import matplotlib.pyplot as plt
from qiskit import QuantumCircuit  # pyright: ignore[reportMissingImports]
from qiskit.quantum_info import Statevector  # pyright: ignore[reportMissingImports]
from qiskit.visualization import (  # pyright: ignore[reportMissingImports]
    plot_bloch_multivector,
    plot_histogram,
    plot_state_qsphere,
)
from qiskit_aer import AerSimulator  # pyright: ignore[reportMissingImports]

# * Hadamard Gate – Superposition
# Create one qubit
qc = QuantumCircuit(1)

# Apply Hadamard gate
qc.h(0)

# Display circuit
print(qc.draw())

# Calculate quantum state
state = Statevector(qc)

print("Quantum state:")
print(state)

# Visualize Bloch sphere
plot_bloch_multivector(state)

plt.show()

# * Quantum Entanglement – Hadamard + CNOT
# Create a circuit with two qubits
qc = QuantumCircuit(2, 2)

# Apply Hadamard gate to qubit 0
qc.h(0)

# Apply CNOT gate
qc.cx(0, 1)

# Display circuit before measurement
print("Quantum Circuit:")
print(qc.draw())

# Calculate quantum state before measurement
state = Statevector.from_instruction(qc.remove_final_measurements(inplace=False))

print("\nEntangled quantum state:")
print(state)

# Add measurements
qc.measure([0, 1], [0, 1])

# Run simulation
simulator = AerSimulator()

result = simulator.run(qc, shots=1024).result()

counts = result.get_counts()

print("\nMeasurement results:")
print(counts)

# Plot histogram
plot_histogram(counts)

plt.show()

# * Visualizing the Bell State
# Create two-qubit circuit
qc = QuantumCircuit(2)

# Create entanglement
qc.h(0)
qc.cx(0, 1)

# Get statevector
state = Statevector(qc)

# Display quantum state
print(state)

# Visualize on Q-sphere
plot_state_qsphere(state)

plt.show()
