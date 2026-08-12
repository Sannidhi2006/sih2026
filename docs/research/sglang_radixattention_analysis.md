# Research: SGLang vs. vLLM for Multi-Turn Socratic Sessions

## The Core Thesis
While many inference engine recommendations default to "newer/faster," the choice of **SGLang over vLLM** is structurally dictated by the specific interaction shape of this product: a long, multi-turn Socratic session. This pattern is characterized by a massive, shared, and incrementally growing system prompt and conversation history reused across many turns. SGLang's core innovation—**RadixAttention**—is purpose-built for exactly this caching access pattern.

## 1. The Interaction Shape: Multi-Turn Socratic Sessions
A Socratic session (or any complex agentic interaction) exhibits a distinct memory access pattern:
- **Massive Static Prefix:** The system instructions, tool definitions, and pedagogical guidelines remain completely static across the session.
- **Incremental Growth (Append-Only):** The conversation history grows linearly, turn by turn, appending user responses and assistant replies.
- **Branching/Self-Correction:** The agent might generate multiple potential reasoning paths internally before finalizing a response to the user.

In this scenario, recomputing the Key-Value (KV) cache for the identical history on every single turn is computationally wasteful. Efficient inference requires natively recognizing and reusing the previously computed KV cache.

## 2. Why vLLM's Prefix Caching Falls Short Here
vLLM manages memory fragmentation exceptionally well using **PagedAttention**. To handle prefix caching (Automatic Prefix Caching - APC), vLLM typically relies on **hash-based block mapping**. 
- **Block-Level Granularity:** It hashes sequences of tokens into fixed-size blocks. For a prefix to be reused, the blocks must match exactly.
- **The Limitation:** Hash-based matching is highly effective for static, templated batch inference (e.g., sending the same base prompt to 1,000 parallel requests). However, in dynamic, incrementally growing multi-turn chats, the hash-based mechanism can be brittle when dealing with overlapping sequences of arbitrary token lengths, often leading to cache misses and unnecessary recomputation across turns.

## 3. The Structural Advantage of SGLang and RadixAttention
SGLang explicitly targets the problem of complex, structured generation calls sharing overlapping context. Its runtime engine implements **RadixAttention**, which fundamentally alters how the KV cache is stored and retrieved.

- **Radix Tree Structure:** Instead of hashing fixed blocks, RadixAttention stores the KV cache in a **radix tree** (a space-optimized trie). Every node in the tree represents a sequence of tokens.
- **Prefix Matching at the Token Sequence Level:** When a new turn begins, RadixAttention traverses the radix tree to find the longest exact matching prefix of tokens. It doesn't rely on strict block boundaries.
- **Perfect Fit for Multi-Turn:** Because a Socratic session is essentially a single path down a radix tree that grows slightly longer on each turn, SGLang achieves near-perfect cache hit rates for the shared history. It only computes the KV cache for the newest tokens.
- **Zero-Overhead Branching:** If the Socratic agent branches out (e.g., evaluating two different hints internally before speaking), the radix tree natively forks at that exact token, sharing the entire prior history in memory perfectly between the two branches without duplication.

*(Source: "SGLang: Efficient Execution of Structured Language Model Programs", Zheng et al., NeurIPS 2024 / arXiv:2312.07104)*

## Conclusion
The recommendation for SGLang over vLLM is not merely a preference for a newer tool. It is a strict architectural alignment. The radix tree KV cache management in SGLang mathematically maps onto the append-only, high-overlap prefix access pattern of a multi-turn Socratic session. This results in significantly lower Time-To-First-Token (TTFT) and higher throughput for this specific workload compared to vLLM's hash-based approach.
