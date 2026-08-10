# Infrastructure & Architecture Research Analysis (August 2026)

## 1. Multi-Agent Orchestration: LangGraph & Alternatives
**Alternatives Comparison:**
- **LangGraph:** Widely considered the most mature for production. It excels at complex, stateful, cyclical enterprise workflows requiring "durable execution" (pause, resume, and time-travel).
- **CrewAI:** Best for rapid prototyping of role-based agent teams. Fast setup but provides less granular control over complex non-linear states compared to LangGraph.
- **AutoGen:** Excellent for dynamic conversational agents, but debugging non-linear conversational loops is notoriously difficult in production.
- **DSPy:** This is an *optimization layer* (declarative programming for prompts and LLM logic), not an orchestration layer. It is best used *alongside* LangGraph to optimize node logic.

**Verification of `DeltaChannels >= 1.2`:**
- **Status:** **False / Hallucination**. A direct search of the official LangGraph documentation (`site:langchain-ai.github.io`) yields zero results for "DeltaChannels". This feature does not exist.
- *Primary Source:* [LangGraph Documentation Search](https://langchain-ai.github.io/)

## 2. Event Streaming: Redpanda vs Kafka & Others
**Performance & Choice:**
- Redpanda remains superior to Apache Kafka, NATS JetStream, and Pulsar in terms of raw throughput per core and predictable tail latency (P99).
- Its C++ Seastar (thread-per-core) architecture avoids JVM garbage collection pauses, reaching significantly higher throughput than Kafka on identical NVMe-backed hardware.
- Operational complexity is lower as it runs as a single binary without ZooKeeper or external dependencies.
- *Primary Sources:* [AutoMQ / Sivaro Benchmarks 2026](https://automq.com)

## 3. UA-MCTS and Lock-Free MCTS
**UA-MCTS (Uncertainty-Aware Monte Carlo Tree Search):**
- **Status:** **Published & Real**. The foundational paper is *"Monte Carlo Tree Search in the Presence of Model Uncertainty"* (Farnaz Kohankhaki et al., University of Alberta). Recent papers apply it to LLMs, such as the SMART framework: *"Sycophancy Mitigation Through Reinforcement Learning with Uncertainty-Aware Adaptive Reasoning Trajectories"* (EMNLP).
**Lock-Free MCTS:**
- **Status:** **Real**. It avoids mutex/spinlock bottlenecks by leveraging atomic operations (compare-and-swap) and pre-allocated memory. Famously implemented in the Fuego Go program.
**Depth<=2, Width<=2 Configuration:**
- **Verdict:** **Over-engineering**. Running MCTS with a max depth and width of 2 effectively reduces the algorithm to a tiny beam search or greedy look-ahead (evaluating only 4 terminal states). The overhead of maintaining an MCTS tree and UCB calculations is unjustified for such a shallow search space.

## 4. Client Architecture: PWA vs Native
**Offline-First PWA (256kbps budget):**
- **Status:** Highly viable. The Chromium **Project Fugu** (Web Capabilities Project) has successfully shipped numerous APIs (file system, Bluetooth, WebHID) bridging the gap between web and native. 
- **React Native / Flutter:** Better *only* if the app requires deep native OS integrations not covered by Fugu (e.g., custom hardware sensors, specific background processing) or requires a strict App Store presence. For an offline-first tool, a well-optimized PWA avoids the App Store tax and friction.
- *Primary Source:* [Chrome Capabilities Status (Project Fugu)](https://developer.chrome.com/docs/capabilities/status)

## 5. API Gateway: Custom Rust (axum/tokio) vs Envoy/Kong
- **Envoy/Kong:** Industry standards. Highly optimized C++ engines providing rate-limiting, auth, and routing out of the box. 
- **Rust (axum/tokio):** Exceptionally fast with extremely low overhead, but requires building gateway features from scratch.
- **Is it worth it?** Only if the system requires highly specific, non-standard business logic at the gateway edge (e.g., custom AI token streaming inspection). Otherwise, deploying Envoy and writing Wasm filters is much more operationally efficient.
- *Primary Sources:* [Envoy Proxy Architecture](https://www.envoyproxy.io/), [Tokio Framework](https://tokio.rs/)

## 6. Database Stack: Postgres + Redis + Milvus
- **Unified Alternative:** A stack using Postgres 16 (with `pgvector`) + Redis, or a managed platform like **Supabase**, is vastly simpler and recommended for startups.
- **pgvector vs Milvus:** `pgvector` easily handles up to 10M-100M vectors and allows ACID transactional joins between relational data and embeddings. Milvus should only be introduced if scaling to **billion-scale** vectors or requiring distributed GPU-accelerated indexing. Starting with `pgvector` eliminates the operational overhead of a standalone Milvus cluster.
- *Primary Sources:* [PostgreSQL pgvector](https://github.com/pgvector/pgvector), [VectorDBBench](https://github.com/zilliztech/VectorDBBench)

## 7. Cost Analysis (GCP - Monthly Estimate)
- **1x A100 80GB GPU (a2-ultragpu-1g):** ~$3,700 (On-Demand) / ~$1,970 (Spot)
- **1x n2d-standard-8 Confidential VM:** ~$200 base compute + ~$48.46 Confidential Computing surcharge = ~$248.46
- **Managed Milvus / Redpanda / Postgres / Redis:** Easily adds $1,000 - $2,500 depending on cluster size and cross-AZ data transfer.
- **Total:** ~$5,000 - $6,500 / month (On-Demand).
- **Viability:** High for an AI startup with seed funding, but financially excessive if bootstrapped. Spot instances or serverless GPU options should be considered to mitigate the massive $3,700/mo A100 cost.
- *Primary Source:* [Google Cloud Pricing Calculator](https://cloud.google.com/products/calculator)
