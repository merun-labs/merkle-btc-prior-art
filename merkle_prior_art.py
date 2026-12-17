#!/usr/bin/env python3
"""
merkle-btc-prior-art — Reference Artifact for ZND-19 (v1.2.0)
Cryptographic Timestamp Anchoring via RFC 9162 (formerly RFC 6962) Domain-Separated
SHA-256 Merkle Trees on Bitcoin
Author: R. Morbeck (Merun Labs, Brasilia, DF, Brazil) | ORCID: 0009-0009-8291-4263
License: MIT

v1.2 Upgrades:
  - True RFC 9162 §2.1 / RFC 6962 §2.1 Merkle Tree Hash MTH(D[0:n]) splitting at largest
    power of 2 strictly less than n — NEVER duplicates odd leaves (eliminating CVE-2012-2459).
  - Exact RFC 9162 §2.1.3 audit inclusion path PATH(m, D[0:n]).
  - Verifies both 0x00/0x01 second-preimage defense AND root([a,b,c]) != root([a,b,c,c]).
  - Measures pure verify_proof latency cleanly (median of 15 passes), separated from proof generation.
"""

from __future__ import annotations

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


def sha256(data: bytes) -> bytes:
    return hashlib.sha256(data).digest()


def hash_leaf(file_digest: bytes) -> bytes:
    """RFC 9162 / RFC 6962 domain-separated leaf hash: SHA256(0x00 || file_digest)."""
    return sha256(LEAF_PREFIX + file_digest)


def hash_node(left: bytes, right: bytes) -> bytes:
    """RFC 9162 / RFC 6962 domain-separated internal node hash: SHA256(0x01 || left || right)."""
    return sha256(NODE_PREFIX + left + right)


def largest_pow2_lt(n: int) -> int:
    """Largest power of 2 strictly less than n (for n >= 2)."""
    return 1 << ((n - 1).bit_length() - 1)


def mth(leaves: List[bytes]) -> bytes:
    """Exact RFC 9162 §2.1 Merkle Tree Hash over already-domain-separated leaf hashes."""
    n = len(leaves)
    if n == 0:
        return sha256(b"")
    if n == 1:
        return leaves[0]
    k = largest_pow2_lt(n)
    return hash_node(mth(leaves[:k]), mth(leaves[k:]))


def audit_path(index: int, leaves: List[bytes]) -> List[Tuple[str, bytes]]:
    """Exact RFC 9162 §2.1.3 inclusion proof path from leaf index to MTH root."""
    n = len(leaves)
    if n <= 1:
        return []
    k = largest_pow2_lt(n)
    if index < k:
        sub = audit_path(index, leaves[:k])
        sub.append(("R", mth(leaves[k:])))
        return sub
    sub = audit_path(index - k, leaves[k:])
    sub.append(("L", mth(leaves[:k])))
    return sub


class MerkleTree:
    def __init__(self, leaf_digests: List[bytes]):
        if not leaf_digests:
            raise ValueError("Merkle tree requires at least one leaf.")
        self.digests = list(leaf_digests)
        self.leaves = [hash_leaf(d) for d in leaf_digests]
        self._root = mth(self.leaves)

    @property
    def root(self) -> bytes:
        return self._root

    def proof(self, index: int) -> List[Tuple[str, bytes]]:
        if index < 0 or index >= len(self.leaves):
            raise IndexError("Leaf index out of range.")
        return audit_path(index, self.leaves)


def verify_proof(file_digest: bytes, proof: List[Tuple[str, bytes]], expected_root: bytes) -> bool:
    if len(file_digest) != 32:
        return False
    cur = hash_leaf(file_digest)
    for side, sibling in proof:
        if len(sibling) != 32:
            return False
        if side == "R":
            cur = hash_node(cur, sibling)
        elif side == "L":
            cur = hash_node(sibling, cur)
        else:
            return False
    return cur == expected_root


def main() -> None:
    print("ZND-19 v1.2: RFC 9162 Domain-Separated SHA-256 Merkle Batch Anchoring Benchmark & Verification")
    print("=" * 92)
    batch_sizes = [1, 2, 4, 8, 12, 16, 25, 32, 50, 64, 128, 256, 1024]
    print(f"{'N':>5} | {'vB/work':>8} | {'Savings':>8} | {'MaxD':>4} | {'MaxPrfB':>7} | {'Build us':>9} | {'Verify us':>9} | {'Integrity'}")
    print("-" * 92)

    for n in batch_sizes:
        digests = [sha256(f"merun-open-research-doc-{n}-{i}".encode("utf-8")) for i in range(n)]

        # Build latency (median of 15 runs)
        b_times = []
        tree = None
        for _ in range(15):
            t0 = time.perf_counter_ns()
            tree = MerkleTree(digests)
            b_times.append((time.perf_counter_ns() - t0) / 1000.0)
        b_times.sort()
        build_us = b_times[7]
        assert tree is not None

        # Precompute proofs once, then check integrity + 1-bit tamper on varying bit positions
        proofs = [tree.proof(i) for i in range(n)]
        ok_all = True
        tamper_rejected = 0
        for i, d in enumerate(digests):
            if not verify_proof(d, proofs[i], tree.root):
                ok_all = False
            byte_pos = i % 32
            bit_mask = 1 << (i % 8)
            bad = d[:byte_pos] + bytes([d[byte_pos] ^ bit_mask]) + d[byte_pos + 1:]
            if not verify_proof(bad, proofs[i], tree.root):
                tamper_rejected += 1
        assert ok_all and tamper_rejected == n

        # Pure per-leaf verify_proof latency (median of 15 passes across all N leaves)
        v_times = []
        for _ in range(15):
            t0 = time.perf_counter_ns()
            for i in range(n):
                if not verify_proof(digests[i], proofs[i], tree.root):
                    raise AssertionError("verify_proof failed")
            v_times.append(((time.perf_counter_ns() - t0) / 1000.0) / n)
        v_times.sort()
        verify_us = v_times[7]

        depth = math.ceil(math.log2(n)) if n > 1 else 0
        proof_bytes = depth * 32
        vb_per_work = TX_BASE_VBYTES / n
        savings_pct = (1.0 - (1.0 / n)) * 100.0
        status = f"PASS ({n}/{n}, tamper={tamper_rejected}/{n})"
        print(f"{n:5d} | {vb_per_work:8.2f} | {savings_pct:7.2f}% | {depth:4d} | {proof_bytes:7d} | {build_us:9.1f} | {verify_us:9.2f} | {status}")

    # Security checks: (1) 0x00/0x01 second-preimage defense, (2) CVE-2012-2459 odd-leaf duplication immunity
    d0 = sha256(b"doc-alpha")
    d1 = sha256(b"doc-beta")
    d2 = sha256(b"doc-gamma")
    t2 = MerkleTree([d0, d1])
    forged_leaf_as_internal = hash_leaf(hash_leaf(d0) + hash_leaf(d1))
    assert forged_leaf_as_internal != t2.root, "Domain separation broken!"

    t3 = MerkleTree([d0, d1, d2])
    t4_dup = MerkleTree([d0, d1, d2, d2])
    assert t3.root != t4_dup.root, "CVE-2012-2459 odd-leaf duplication collision!"
    print("-" * 92)
    print(f"SECURITY_CHECKS: PASS (0x00/0x01 domain sep + CVE-2012-2459 immune: root3!=root4; root2={t2.root.hex()[:16]}...)")


if __name__ == "__main__":
    main()
