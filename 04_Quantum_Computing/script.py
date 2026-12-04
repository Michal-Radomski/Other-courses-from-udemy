# Import Qiskit libraries
from qiskit import QuantumCircuit  # pyright: ignore[reportMissingImports]
from qiskit_aer import AerSimulator  # pyright: ignore[reportMissingImports]

# Create a quantum circuit with 2 qubits and 2 classical bits
qc = QuantumCircuit(2, 2)

# Apply Hadamard gate to the first qubit
qc.h(0)

# Apply CNOT gate (entanglement)
qc.cx(0, 1)

# Measure both qubits
qc.measure([0, 1], [0, 1])

# Display the quantum circuit
print(qc.draw())

# Run the circuit on a simulator
simulator = AerSimulator()

job = simulator.run(qc, shots=1024)

# Get results
result = job.result()
counts = result.get_counts()

# Print measurement results
print("Measurement results:", counts)
