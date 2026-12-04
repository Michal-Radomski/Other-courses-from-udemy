import matplotlib.pyplot as plt
from qiskit import QuantumCircuit  # pyright: ignore[reportMissingImports]
from qiskit.quantum_info import Statevector  # pyright: ignore[reportMissingImports]
from qiskit.visualization import plot_bloch_multivector  # pyright: ignore[reportMissingImports]

# * Quantum X Gate
# Create a quantum circuit with one qubit
qc = QuantumCircuit(1)

# Initial state: |0>
print("Initial state:")
print(Statevector(qc))

# Apply Pauli-X gate
qc.x(0)

# Display circuit
print("\nQuantum Circuit:")
print(qc.draw())

# Calculate final quantum state
final_state = Statevector(qc)

print("\nFinal state:")
print(final_state)

# Display Bloch sphere
plot_bloch_multivector(final_state, title="Bloch Sphere - Pauli X Gate")

plt.show()

# * Compare X, Y, Z and Hadamard gates
gates = {"X Gate": "x", "Y Gate": "y", "Z Gate": "z", "Hadamard Gate": "h"}

for name, gate in gates.items():
    qc = QuantumCircuit(1)

    if gate == "x":
        qc.x(0)
    elif gate == "y":
        qc.y(0)
    elif gate == "z":
        qc.z(0)
    elif gate == "h":
        qc.h(0)

    state = Statevector(qc)

    print(f"\n{name}:")
    print(state)

    plot_bloch_multivector(state, title=name)

    plt.show()
