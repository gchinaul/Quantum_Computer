import sys
from pathlib import Path

# import ibm_runtime_utils.py
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

# flake8 : noqa : E402
from ibm_runtime_utils import get_service
from qiskit_aer import Aer

def list_simulators() -> None:
    print("Simulated Quantum Computers:")
    for backend in Aer.backends():
        print(f"\t{backend.name:<32} has  0 queues")
    print()

def list_real_backends() -> None:
    service = get_service()
    backends = service.backend()

    print("Real Quantum Computers:")
    if not backends:
        print("\t(no backend with this account / IBM)")
        return
    for backend in backends:
        status = backend.status()
        print(
            f"\t{backend.name:<20} has {status.pending_jobs:>4} queues "
            f"with {backend.num_qubits:>3} qubits"
        )

def main() -> None:
    list_simulators()
    try:
        list_real_backends()
    except SystemExit:
        raise
    except Exception as exc:
        sys.exit(f"Error with IBM Platform : {exc}")

if __name__ = "__main__":
    main()
