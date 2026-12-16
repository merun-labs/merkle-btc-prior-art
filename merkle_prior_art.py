#!/usr/bin/env python3
"""
merkle-btc-prior-art — Reference Artifact for ZND-19
Cryptographic Prior-Art Anchoring via Domain-Separated SHA-256 Merkle Trees on Bitcoin
Author: R. Morbeck (Merun Labs, Brasilia, DF, Brazil) | ORCID: 0009-0009-8291-4263
License: MIT
"""
import hashlib
import math
import time
from typing import List, Tuple

LEAF_PREFIX = b"\x00"
NODE_PREFIX = b"\x01"

# Standard P2WPKH (SegWit v0) Bitcoin transaction virtual-byte (vByte) geometry:
#   Header + segwit marker/flag: 10.5 vB
#   1x P2WPKH input (witness discounted 1/4): 68.0 vB
#   1x P2WPKH change output: 31.0 vB
#   1x OP_RETURN output (8B value + 1B scriptLen + 1B OP_RETURN + 1B push32 + 32B Merkle root): 43.0 vB
#   Total single-anchor batch TX: 152.5 -> 153 vB (ceil)
TX_BASE_VBYTES = 153.0
# Single unbatched anchor carrying 64B OP_RETURN (32B file + 32B metadata) = 185 vB;
# conservative baseline with 32B OP_RETURN = 153 vB per individual work.

def sha256(data: bytes) -> bytes:
    return hashlib.sha256(data).digest()

def hash_leaf(file_digest: bytes) -> bytes:
    """RFC 6962 domain-separated leaf hash: SHA256(0x00 || file_digest)."""
    return sha256(LEAF_PREFIX + file_digest)

def hash_node(left: bytes, right: bytes) -> bytes:
    """RFC 6962 domain-separated internal node hash: SHA256(0x01 || left || right)."""
    return sha256(NODE_PREFIX + left + right)

class MerkleTree:
    def __init__(self, leaf_digests: List[bytes]):
        if not leaf_digests:
            raise ValueError("Merkle tree requires at least one leaf.")
        self.leaves = [hash_leaf(d) for d in leaf_digests]
        self.levels: List[List[bytes]] = [self.leaves]
        cur = self.leaves
        while len(cur) > 1:
            nxt: List[bytes] = []
            for i in range(0, len(cur), 2):
                left = cur[i]
                right = cur[i + 1] if (i + 1) < len(cur) else cur[i]
                nxt.append(hash_node(left, right))
            self.levels.append(nxt)
            cur = nxt

    @property
    def root(self) -> bytes:
        return self.levels[-1][0]

    def proof(self, index: int) -> List[Tuple[str, bytes]]:
        if index < 0 or index >= len(self.leaves):
            raise IndexError("Leaf index out of range.")
        path: List[Tuple[str, bytes]] = []
        idx = index
        for level in self.levels[:-1]:
            if idx % 2 == 0:
                sib = level[idx + 1] if (idx + 1) < len(level) else level[idx]
                path.append(("R", sib))
            else:
                sib = level[idx - 1]
                path.append(("L", sib))
            idx //= 2
        return path

def verify_proof(file_digest: bytes, proof: List[Tuple[str, bytes]], expected_root: bytes) -> bool:
    cur = hash_leaf(file_digest)
    for side, sibling in proof:
        if side == "R":
            cur = hash_node(cur, sibling)
        elif side == "L":
            cur = hash_node(sibling, cur)
        else:
            return False
    return cur == expected_root

def main():
    print("ZND-19: Domain-Separated SHA-256 Merkle Batch Anchoring Benchmark & Verification")
    print("=" * 84)
    batch_sizes = [1, 2, 4, 8, 12, 16, 25, 32, 50, 64, 128, 256, 1024]
    print(f"{'N':>5} | {'vB/work':>8} | {'Savings':>8} | {'Depth':>5} | {'Proof B':>7} | {'Build us':>9} | {'Verify us':>9} | {'Integrity'}")
    print("-" * 84)

    for n in batch_sizes:
        # Deterministically synthesize N document SHA-256 digests
        digests = [sha256(f"merun-open-research-doc-{n}-{i}".encode("utf-8")) for i in range(n)]

        # Measure build time (median of 15 runs)
        b_times = []
        tree = None
        for _ in range(15):
            t0 = time.perf_counter_ns()
            tree = MerkleTree(digests)
            b_times.append((time.perf_counter_ns() - t0) / 1000.0)
        b_times.sort()
        build_us = b_times[7]

        # Verify ALL N inclusion proofs + 1-bit tamper test on every leaf
        t0 = time.perf_counter_ns()
        ok_all = True
        tamper_rejected = 0
        for i, d in enumerate(digests):
            pr = tree.proof(i)
            if not verify_proof(d, pr, tree.root):
                ok_all = False
            # Flip 1 bit in leaf digest -> must fail verification
            bad = bytes([d[0] ^ 0x01]) + d[1:]
            if not verify_proof(bad, pr, tree.root):
                tamper_rejected += 1
        verify_us = ((time.perf_counter_ns() - t0) / 1000.0) / n

        depth = math.ceil(math.log2(n)) if n > 1 else 0
        proof_bytes = depth * 32
        vb_per_work = TX_BASE_VBYTES / n
        savings_pct = (1.0 - (1.0 / n)) * 100.0
        status = f"PASS ({n}/{n}, tamper={tamper_rejected}/{n})" if (ok_all and tamper_rejected == n) else "FAIL"
        assert ok_all and tamper_rejected == n
        print(f"{n:5d} | {vb_per_work:8.2f} | {savings_pct:7.2f}% | {depth:5d} | {proof_bytes:7d} | {build_us:9.1f} | {verify_us:9.2f} | {status}")

    # Second-preimage attack resistance check (RFC 6962 domain separation):
    # Verify that presenting an internal node concatenation (left || right) as a leaf produces a DIFFERENT hash!
    d0 = sha256(b"doc-alpha")
    d1 = sha256(b"doc-beta")
    t2 = MerkleTree([d0, d1])
    forged_leaf_as_internal = hash_leaf(hash_leaf(d0) + hash_leaf(d1))
    assert forged_leaf_as_internal != t2.root, "Domain separation broken!"
    print("-" * 84)
    print(f"SECOND_PREIMAGE_DEFENSE: PASS (0x00/0x01 domain separation verified; root={t2.root.hex()[:16]}...)")

if __name__ == "__main__":
    main()
