# 2 qbits for Bell state 1/sqrt(2) * (|00> + |11>)
# with Hadamard and intrication local exec with 500 shots


import matplotlib
matplotlib.use('Agg')
from pathlib import Path

from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram

OUTPUT_DIR = Path(__file__).resolve().parent
SHOTS = 500

def build_circuit() -> QuantumCircuit:
    qc = QuantumCircuit(2, 2, name="bell_state")
    qc.h(0)         #q0
    qc.cx(0, 1)     #q1 copy q0 state
    qc.measure([0, 1], [0, 1])
    return qc

def main() -> None:
    qc = build_circuit()
    print(qc.draw(output="text"))

    fig_circuit = qc.draw(output="mpl")
    fig_circuit.savefig(OUTPUT_DIR / "circuit_entanglement.png")

    simulator = AerSimulator()
    compiled = transpile(qc, simulator)
    result = simulator.run(compiled, shots=SHOTS).result()
    counts = result.get_counts()

    print(f"\nresult {SHOTS} shots : {counts}")

    fig_hist = plot_histogram(counts, title="Intrication - 1/sqrt(2)(|00>+|11>)")
    fig_hist.savefig(OUTPUT_DIR / "histogram_entanglement.png")

    print("save here (.png)")

if __name__ == "__main__":
    main()
