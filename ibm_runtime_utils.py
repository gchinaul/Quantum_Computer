import os
import sys
from pathlib import Path

TOKEN_ENV_VAR = "IBM_QUANTUM_TOKEN"
TOKEN_FILENAME = ".ibm_token"

def get_ibm_token() -> str:
    token = os.environ.get(TOKEN_ENV_VAR)
    if token:
        return token.strip()

    project_root = Path(__file__).resolve().parent
    token_file = project_root / TOKEN_FILENAME
    if token_file.exists():
        token = token_file.read_text(encoding="utf-8").strip()
        if token:
            return token

    sys.exit(
        "\n ERROR no token IBM \n"
    )

def get_service():
    from qiskit_ibm_runtime import QiskitRuntimeService

    try:
        return QiskitRuntimeService()
    except Exception:
        token = get_ibm_token()
        return QiskitRuntimeService(channel="ibm_quantum_platform", token=token)

