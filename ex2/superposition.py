# 1 qubit with state : 1/sqrt(2) * (|0> + |1>)
# with Hadmard door (H)
# exec with localy simulator AER with 500 shots, result plot_histo

# Source - https://stackoverflow.com/a/65302506
# Posted by Andrea
# Retrieved 2026-09-29, License - CC BY-SA 4.0

import matplotlib
matplotlib.use('Agg')
from pathlib import Path

from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram

OUTPUT_DIR = Path(__file__).resolve().parent
SHOTS = 500

def build_circuit() -> QuantumCircuit:
    qc = QuantumCircuit(1, 1, name="superposition")
    qc.h(0) #Hadmard door : |0> -> 1/sqrt(2)(|0> + |1>)
    qc.measure(0, 0)
    return qc

def main() -> None:
    qc = build_circuit()
    print(qc.draw(output="text"))

    fig_circuit = qc.draw(output="mpl")
    fig_circuit.savefig(OUTPUT_DIR / "circuit_superposition.png")

    simulator = AerSimulator()
    compiled = transpile(qc, simulator)
    result = simulator.run(compiled, shots=SHOTS).result()
    counts = result.get_counts()

    print(f"\nResult {SHOTS} shots : {counts}")

    fig_hist = plot_histogram(counts, title="Superposition - 1/sqrt(2)(|0>+|1>)")
    fig_hist.savefig(OUTPUT_DIR / "histogram_superposition.png")
    print("save here (.png)")

if __name__ == "__main__":
    main()
