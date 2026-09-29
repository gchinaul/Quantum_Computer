# 2 qbits for Bell state 1/sqrt(2) * (|00> + |11>)
# with Hadamard and intrication local exec with 500 shots
# but real quantum computer now


import matplotlib
matplotlib.use('Agg')
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from ibm_runtime_utils import get_service

from qiskit import QuantumCircuit
from qiskit.transpiler.preset_passmanagers import generate_preset_pass_manager
from qiskit.visualization import plot_histogram
from qiskit_ibm_runtime import SamplerV2 as Sampler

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

    service = get_service()

    backend = service.least_busy(operational=True, min_num_qubits=2)
    print(
        "f\nBackend : {backend.name}"
        f"({backend.num_qubits} qubits, {backend.status().pending_jobs} jobs)"
    )

    pass_manager = generate_preset_pass_manager(backend=backend, optimization_level=1)
    isa_circuit = pass_manager.run(qc)

    sampler = Sampler(mode=backend)
    job = sampler.run([isa_circuit], shots=SHOTS)
    print(f" Job send (id={job.job_id()}) wait pleas")

    result = job.result()
    counts = result[0].data.c.get_counts()

    print(f"\nresult {SHOTS} shots (real, with noise : {counts})")

    fig = plot_histogram(counts, title=f"State Bell {backend.name} (real noise)")
    fig.savefig(OUTPUT_DIR / "histogram_hardware.png")
    print("save histogram see ex3 pleas")

if __name__ == "__main__":
    main()
