import math
import matplotlib
matplotlib.use('Agg')

from pathlib import Path

from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram

OUTPUT_DIR = Path(__file__).resolve().parent
SHOTS = 1000

def example_oracle_111(n_qubits: int = 3) -> QuantumCircuit:
    qc = QuantumCircuit(n_qubits, name="oracle_|111...1>")
    qc.h(n_qubits - 1)
    if n_qubits == 1:
        qc.z(0)
    else:
        qc.mcx(list(range(n_qubits - 1)), n_qubits - 1)
    qc.h(n_qubits - 1)
    return qc

def oracle_marking_state(target: str) -> QuantumCircuit:
    n = len(target)
    qc = QuantumCircuit(n, name=f"oracle_|{target}>")

    zero_qubits = [n - 1 - i for i, bit in enumerate(target) if bit == "0"]
    qc.x(zero_qubits)

    qc.h(n - 1)
    if n == 1:
        qc.z(0)
    else:
        qc.mcx(list(range(n - 1)), n - 1)
    qc.h(n - 1)

    qc.x(zero_qubits)
    return qc

def diffuser(n_qubits: int) -> QuantumCircuit:
    qc = QuantumCircuit(n_qubits, name="Diffuser")
    qc.h(range(n_qubits))
    qc.x(range(n_qubits))

    qc.h(n_qubits - 1)
    if n_qubits == 1:
        qc.z(0)
    else:
        qc.mcx(list(range(n_qubits - 1)), n_qubits - 1)
    qc.h(n_qubits - 1)

    qc.x(range(n_qubits))
    qc.h(range(n_qubits))
    return qc

def optimal_iteration(n_qubits: int, n_solutions: int = 1) -> int:
    n_states = 2 ** n_qubits
    return max(1, math.floor((math.pi / 4) * math.sqrt(n_states / n_solutions)))

def build_grover_circuit(oracle: QuantumCircuit, n_qubits: int, n_iterations: int) -> QuantumCircuit:
    qc = QuantumCircuit(n_qubits, n_qubits, name="grover")

    qc.h(range(n_qubits))
    qc.barrier()

    for _ in range(n_iterations):
        qc.compose(oracle, inplace=True)
        qc.barrier()
        qc.compose(diffuser(n_qubits), inplace=True)
        qc.barrier()

    qc.measure(range(n_qubits), range(n_qubits))
    return qc

def run_grover(oracle: QuantumCircuit, n_qubits: int, n_solutions: int = 1, label: str = "grover"):
    n_iter = optimal_iteration(n_qubits, n_solutions)
    qc = build_grover_circuit(oracle, n_qubits, n_iter)

    simulator = AerSimulator()
    compiled = transpile(qc, simulator)
    result = simulator.run(compiled, shots=SHOTS).result()
    counts = result.get_counts()

    best = max(counts, key=counts.get)
    proba = counts[best] / SHOTS
    print(
        f"[{label}] N={2**n_qubits}, {n_iter} iter -> result "
        f"= {best} (proba ~{proba:.1%} sur {SHOTS} shots)"
    )

    fig = plot_histogram(counts, title=f"Grover search - {label} ({n_iter} iter)")
    fig.savefig(OUTPUT_DIR / f"histogram_{label}.png")
    return qc, counts

def main() -> None:
    n = 3
    oracle = example_oracle_111(n)
    print(f" Oracle 3 qubits marquant |111> ")
    qc, _= run_grover(oracle, n, n_solutions=1, label="oracle_111")
    print(qc.draw(output="text"))

    target = "1011"
    n2 = len(target)
    oracle2 = oracle_marking_state(target)
    print(f"\n Oracle {n2} qubits |{target}> ")
    run_grover(oracle2, n2, n_solutions=1, label=f"oracle_{target}")

if __name__ == "__main__":
    main()
