from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram

OUTPUT_DIR = Path(__file__).resolve().parent
N_INPUT_QUBITS = 3
SHOTS = 500

def oracle_constant(qc: QuantumCircuit, value: int = 0) -> None:
    if value == 1:
        qc.x(N_INPUT_QUBITS)

def orcale_balanced_parity(qc: QuantumCircuit, flipped_inputs=(0, 1, 2)) -> None:
    ancilla = N_INPUT_QUBITS
    for qubit in flipped_inputs:
        qc.x(qubit)
    for qubit in flipped_inputs:
        qc.cx(qubit, ancilla)
    for qubit in flipped_inputs:
        qc.x(qubit)

def build_deutsch_jozsa(oracle) -> QuantumCircuit:
    n = N_INPUT_QUBITS
    ancilla = n
    qc = QuantumCircuit(n + 1, n, name="deutsch-jozsa")

    qc.x(ancilla)
    qc.h(range(n + 1))
    qc.barrier()

    oracle(qc)
    qc.barrier()

    qc.h(range(n))
    qc.measure(range(n), range(n))
    return qc

def run_and_classify(qc: QuantumCircuit, label: str)-> str:
    simulator = AerSimulator()
    compiled = transpile(qc, simulator)
    result = simulator.run(compiled, shots=SHOTS).result()
    counts = result.get_counts()

    most_frequent = max(counts, key=counts.get)
    verdict = "CONSTANT" if most_frequent == "0" * N_INPUT_QUBITS else "BALANCED"
    print(f"[{label}] i have = {most_frequent} -> Oracle {verdict}")

    fig = plot_histogram(counts, title=f"deutsch-jozsa - {label}")
    fig.savefig(OUTPUT_DIR / f"histogram_{label}.png")
    plt.close(fig)
    return verdict

def main() -> None:
    print(" Oracle Const X with q3")
    qc_constant = build_deutsch_jozsa(lambda qc: oracle_constant(qc, value=1))
    print(qc_constant.draw(output="text"))
    run_and_classify(qc_constant, "oracle_constant")

    print("\n X-CNOT-X q0, q1, q2")
    qc_balanced = build_deutsch_jozsa(orcale_balanced_parity)
    print(qc_balanced.draw(output="text"))
    run_and_classify(qc_balanced, "orcale_balanced")

if __name__ == "__main__":
    main()

