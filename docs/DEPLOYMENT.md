# SLAProof on StudioNet

The recorded deployment finalized with majority agreement on StudioNet, chain ID 61999. The source in this package matches the deployed source bytes. [Contract Explorer](https://explorer-studio.genlayer.com/address/0x694F6aE26A15C52D918568b2F8b6eAbec095D37B) · [Deployment receipt](https://explorer-studio.genlayer.com/tx/0x0810a4d70a352cfb774e63b711e0b4deffd00ba739ae1b86f9be03e819d41ba0)

## Deploy another instance

1. Open [GenLayer Studio](https://studio.genlayer.com/contracts) and select StudioNet.
2. Upload `contracts/sla_proof.py` under **Contracts** and open **Run and Debug**.
3. Use **Normal (Full Consensus)** and deploy with zero constructor arguments. Verify the finalized receipt and successful execution.
4. Read `counts()` for the initial record totals.

Run `make smoke` to check the source, ABI and receipt of the recorded deployment. It makes read-only public RPC calls and uses no wallet.
