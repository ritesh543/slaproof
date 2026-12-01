# SLAProof — Dispute-Aware Service Credits on GenLayer

A GenLayer Intelligent Contract that adjudicates outage evidence and appeals, subtracts scheduled maintenance, and calculates service credits under a billing-period cap.

## StudioNet deployment

- **Address** `0x694F6aE26A15C52D918568b2F8b6eAbec095D37B`
- **Chain ID** 61999
- **Contract source** `contracts/sla_proof.py`
- **Deployment** [Explorer](https://explorer-studio.genlayer.com/address/0x694F6aE26A15C52D918568b2F8b6eAbec095D37B) · [Finalized receipt](https://explorer-studio.genlayer.com/tx/0x0810a4d70a352cfb774e63b711e0b4deffd00ba739ae1b86f9be03e819d41ba0)

## Test the package

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
make check
make smoke
```

The first Direct Mode run downloads the pinned GenVM SDK. `make check` compiles and tests the contract and verifies the release manifest. `make smoke` rechecks the deployed source, schema and receipt.

[Interface](docs/INTERFACE.md) · [Deployment](docs/DEPLOYMENT.md) · [Worked example](examples/WALKTHROUGH.md) · [Test report](verification/TEST_REPORT.md)
