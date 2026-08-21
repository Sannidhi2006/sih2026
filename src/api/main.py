"""
src/api/main.py
===============
Unified FastAPI Application Entrypoint for Self-Sovereign Socratic Engine.

Exposes REST APIs for:
    - Tri-Agent Socratic Dialogue StateGraph (`/api/v1/dialogue/*`)
    - 60-Second Timed Feynman Reflection & PoTI Evaluation (`/api/v1/feynman/*`)
    - pyKT 7 Evidence Vector Capability Tracking (`/api/v1/capability/*`)
    - Ebbinghaus Retention Decay & Pop Quiz Scheduling (`/api/v1/retention/*`)
    - W3C Verifiable Credentials & DigiLocker Setu Gateway (`/api/v1/credentials/*`, `/api/v1/setu/*`)
    - System Health & Diagnostics (`/healthz`, `/api/v1/health`)
"""

from datetime import datetime, timezone
import json
from typing import Any, Dict, List, Optional
import numpy as np

from fastapi import FastAPI, HTTPException, Header, Request, status
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from src.credentials.digilocker_setu_adapter import DigiLockerSetuAdapter
from src.credentials.w3c_credential_engine import (
    CapabilityProfile,
    EvidenceVectorPayload,
    W3CCapabilityCredentialEngine,
)
from src.db.milvus_tangent_store import (
    ConceptNodeVectorRecord,
    MilvusTangentVectorStore,
    VECTOR_DIMENSION,
    VectorSearchQuery,
)
from src.db.redis_langgraph_checkpointer import (
    RedisCheckpointerConfig,
    SocraticRedisCheckpointer,
)
from src.engines.ebbinghaus_decay_engine import EbbinghausDecayEngine
from src.engines.langgraph_state_engine import (
    SocraticDialogueState,
    create_initial_socratic_state,
)
from src.engines.pykt_capability_estimator import (
    EvidenceVectorScores,
    PyktCapabilityEstimator,
)
from src.engines.socratic_graph_engine import (
    PedagogicalAction,
    SocraticDialogueGraph,
)
from src.engines.turing_novice_engine import FeynmanReflectionEvaluator
from src.hyperbolic.poincare_tangent_adapter import (
    PoincareTangentAdapter,
    log0_project,
)


# ==============================================================================
# 1. FastAPI App Initialization & Middleware
# ==============================================================================

app = FastAPI(
    title="Self-Sovereign Socratic Engine API",
    version="2.0.0",
    description="Living Evidence Graph of Human Capability & Demonstrated Competence Paradigm",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global Engine Singletons
checkpointer = SocraticRedisCheckpointer(use_in_memory_fallback=True)
dialogue_graph = SocraticDialogueGraph(checkpointer=checkpointer)
curriculum_store = MilvusTangentVectorStore(use_in_memory_fallback=True)
feynman_evaluator = FeynmanReflectionEvaluator()
capability_estimator = PyktCapabilityEstimator()
decay_engine = EbbinghausDecayEngine()
credential_engine = W3CCapabilityCredentialEngine()
setu_adapter = DigiLockerSetuAdapter()
poincare_adapter = PoincareTangentAdapter()


# ==============================================================================
# 2. Pydantic Request & Response Schemas
# ==============================================================================

class CreateSessionRequest(BaseModel):
    dialogue_id: str
    learner_id: str
    target_concept_id: Optional[str] = "concept_core"
    initial_tangent_vector: Optional[List[float]] = None


class DialogueTurnRequest(BaseModel):
    dialogue_id: str
    learner_utterance: str
    response_latency_seconds: float = 2.0


class FeynmanEvaluationRequest(BaseModel):
    session_id: str
    learner_id: str
    concept_id: str
    explanation_text: str
    duration_seconds: float
    key_concept_keywords: Optional[List[str]] = None
    novice_misconceptions: Optional[List[str]] = None


class CapabilityEvaluationRequest(BaseModel):
    learner_id: str
    skill_node_id: str
    vector_scores: Dict[str, float]
    prior_probability: float = 0.20


class RetentionStatusRequest(BaseModel):
    skill_node_id: str
    stability_days: float
    last_practiced_utc: str
    initial_mastery: float = 1.0


class IssueCredentialRequest(BaseModel):
    profile_id: str
    learner_did: str
    skill_node_id: str
    skill_name: str
    vector_scores: Dict[str, float]
    assessment_condition_hash: str
    tee_attestation_hash: str


class StoreConceptNodeRequest(BaseModel):
    concept_id: str
    curriculum_id: str
    bloom_level: int = Field(..., ge=1, le=6)
    poincare_vector: Optional[List[float]] = None
    tangent_vector: Optional[List[float]] = None
    scalar_norm: Optional[float] = None


class HyperbolicSearchRequest(BaseModel):
    query_vector: List[float]
    top_k: int = 5
    curriculum_id: Optional[str] = None
    min_bloom_level: Optional[int] = None
    max_bloom_level: Optional[int] = None
    is_poincare_vector: bool = True


# ==============================================================================
# 3. Route Handlers
# ==============================================================================

@app.get("/healthz")
@app.get("/api/v1/health")
def get_health() -> Dict[str, Any]:
    """Diagnostic healthcheck endpoint."""
    chk_health = checkpointer.health_check()
    return {
        "status": "UP",
        "service": "socratic-engine-api",
        "version": "2.0.0",
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "checkpointer": chk_health,
    }


@app.post("/api/v1/dialogue/session")
def create_session(req: CreateSessionRequest) -> Dict[str, Any]:
    """Initializes a new Socratic dialogue session."""
    state = create_initial_socratic_state(
        dialogue_id=req.dialogue_id,
        learner_id=req.learner_id,
        initial_concept_tangent_vector=req.initial_tangent_vector,
    )
    chk_id = checkpointer.put(req.dialogue_id, state)
    return {
        "dialogue_id": req.dialogue_id,
        "checkpoint_id": chk_id,
        "status": "INITIALIZED",
    }


@app.post("/api/v1/dialogue/turn")
def execute_dialogue_turn(req: DialogueTurnRequest) -> Dict[str, Any]:
    """Executes a single multi-agent dialogue turn."""
    current_state = checkpointer.get(req.dialogue_id)
    if not current_state:
        # Auto-initialize if session not found
        current_state = create_initial_socratic_state(
            dialogue_id=req.dialogue_id,
            learner_id="learner_default",
        )

    res = dialogue_graph.execute_turn(
        current_state=current_state,
        learner_utterance=req.learner_utterance,
        response_latency_seconds=req.response_latency_seconds,
    )

    return {
        "dialogue_id": req.dialogue_id,
        "turn_count": res.next_state["turn_count"],
        "tutor_response": res.tutor_response.content,
        "pedagogical_action": res.pedagogical_action.value,
        "turn_latency_ms": round(res.turn_latency_ms, 2),
        "checkpoint_id": res.checkpoint_id,
        "pykt_competence": res.next_state.get("pykt_competence_vector", {}),
    }


@app.post("/api/v1/feynman/evaluate")
def evaluate_feynman_reflection(req: FeynmanEvaluationRequest) -> Dict[str, Any]:
    """Evaluates a 60-second Feynman reverse-teaching session and returns PoTI score."""
    metrics = feynman_evaluator.evaluate_session(
        session_id=req.session_id,
        learner_id=req.learner_id,
        concept_id=req.concept_id,
        explanation_text=req.explanation_text,
        duration_seconds=req.duration_seconds,
        key_concept_keywords=req.key_concept_keywords,
        novice_misconceptions=req.novice_misconceptions,
    )
    return {
        "session_id": metrics.session_id,
        "poti_score": metrics.poti_score,
        "simplicity_score": metrics.simplicity_score,
        "concept_fidelity_score": metrics.concept_fidelity_score,
        "misconception_resolution_score": metrics.misconception_resolution_score,
        "demonstrated_competence": metrics.demonstrated_competence,
        "feedback_narrative": metrics.feedback_narrative,
        "detected_jargon_terms": metrics.detected_jargon_terms,
    }


@app.post("/api/v1/capability/evaluate")
def evaluate_capability(req: CapabilityEvaluationRequest) -> Dict[str, Any]:
    """Calculates composite Demonstrated Competence across the 7 Evidence Vectors."""
    scores = EvidenceVectorScores(
        v1_questioning=req.vector_scores.get("v1_questioning", 0.0),
        v2_application=req.vector_scores.get("v2_application", 0.0),
        v3_transfer=req.vector_scores.get("v3_transfer", 0.0),
        v4_explanation=req.vector_scores.get("v4_explanation", 0.0),
        v5_failure=req.vector_scores.get("v5_failure", 0.0),
        v6_recovery=req.vector_scores.get("v6_recovery", 0.0),
        v7_retention=req.vector_scores.get("v7_retention", 0.0),
    )

    res = capability_estimator.evaluate_capability(
        learner_id=req.learner_id,
        skill_node_id=req.skill_node_id,
        vector_scores=scores,
        prior_probability=req.prior_probability,
    )

    return {
        "learner_id": res.learner_id,
        "skill_node_id": res.skill_node_id,
        "composite_probability": res.composite_probability,
        "demonstrated_competence": res.demonstrated_competence,
        "evidence_chain_hash": res.evidence_chain_hash,
        "vector_scores": res.vector_scores.to_dict(),
    }


@app.post("/api/v1/retention/status")
def get_retention_status(req: RetentionStatusRequest) -> Dict[str, Any]:
    """Computes current Ebbinghaus retention decay and pop quiz necessity."""
    snapshot = decay_engine.evaluate_decay_state(
        skill_node_id=req.skill_node_id,
        stability_days=req.stability_days,
        last_practiced_utc=req.last_practiced_utc,
        initial_mastery=req.initial_mastery,
    )
    return {
        "skill_node_id": snapshot.skill_node_id,
        "stability_days": snapshot.stability_days,
        "elapsed_days": snapshot.elapsed_days,
        "current_retention": snapshot.current_retention,
        "pop_quiz_recommended": snapshot.pop_quiz_recommended,
    }


@app.post("/api/v1/credentials/issue")
def issue_w3c_credential(req: IssueCredentialRequest) -> Dict[str, Any]:
    """Builds and signs a W3C Verifiable Credential v2.0."""
    scores = EvidenceVectorPayload(
        v1_questioning=req.vector_scores.get("v1_questioning", 0.0),
        v2_application=req.vector_scores.get("v2_application", 0.0),
        v3_transfer=req.vector_scores.get("v3_transfer", 0.0),
        v4_explanation=req.vector_scores.get("v4_explanation", 0.0),
        v5_failure=req.vector_scores.get("v5_failure", 0.0),
        v6_recovery=req.vector_scores.get("v6_recovery", 0.0),
        v7_retention=req.vector_scores.get("v7_retention", 0.0),
    )
    profile = CapabilityProfile(
        profile_id=req.profile_id,
        learner_did=req.learner_did,
        skill_node_id=req.skill_node_id,
        skill_name=req.skill_name,
        vector_scores=scores,
        assessment_condition_hash=req.assessment_condition_hash,
        tee_attestation_hash=req.tee_attestation_hash,
        issued_at_utc=datetime.now(timezone.utc).isoformat(),
    )
    vc = credential_engine.build_verifiable_credential(profile)
    return {"verifiable_credential": vc}


@app.post("/api/v1/credentials/verify")
def verify_w3c_credential(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Cryptographically verifies a W3C Verifiable Credential."""
    vc = payload.get("verifiable_credential", payload)
    is_valid, err = credential_engine.verify_credential(vc)
    return {
        "is_valid": is_valid,
        "error_message": err,
    }


@app.post("/api/v1/setu/webhook")
async def handle_setu_webhook(
    request: Request,
    x_setu_signature: Optional[str] = Header(None, alias="X-Setu-Signature"),
) -> Dict[str, Any]:
    """Handles incoming DigiLocker API Setu webhook callbacks."""
    raw_body = await request.body()
    if not x_setu_signature:
        raise HTTPException(status_code=400, detail="Missing X-Setu-Signature header")

    is_valid, event, err = setu_adapter.parse_webhook_event(raw_body, x_setu_signature)
    if not is_valid:
        raise HTTPException(status_code=401, detail=err or "Unauthorized webhook signature")

    return {
        "status": "PROCESSED",
        "txn_id": event.txn_id if event else "",
        "apaar_id": event.apaar_id if event else "",
    }


@app.post("/api/v1/curriculum/nodes")
def store_curriculum_node(req: StoreConceptNodeRequest) -> Dict[str, Any]:
    """
    Stores and indexes a curriculum concept node.
    Performs Log_0 continuous-to-tangent Poincaré projection if poincare_vector is provided.
    """
    if req.poincare_vector:
        record = ConceptNodeVectorRecord.from_poincare_vector(
            concept_id=req.concept_id,
            poincare_vector=req.poincare_vector,
            curriculum_id=req.curriculum_id,
            bloom_level=req.bloom_level,
            adapter=poincare_adapter,
        )
    elif req.tangent_vector and req.scalar_norm is not None:
        record = ConceptNodeVectorRecord(
            concept_id=req.concept_id,
            tangent_vector=req.tangent_vector,
            scalar_norm=req.scalar_norm,
            curriculum_id=req.curriculum_id,
            bloom_level=req.bloom_level,
        )
    else:
        raise HTTPException(
            status_code=400,
            detail="Must provide either poincare_vector or both tangent_vector and scalar_norm",
        )

    res = curriculum_store.insert_records([record])
    return {
        "concept_id": req.concept_id,
        "curriculum_id": req.curriculum_id,
        "bloom_level": req.bloom_level,
        "scalar_norm": record.scalar_norm,
        "insert_count": res.get("insert_count", 1),
        "status": "INDEXED",
    }


@app.post("/api/v1/curriculum/hyperbolic-search")
def search_curriculum_hyperbolic(req: HyperbolicSearchRequest) -> Dict[str, Any]:
    """
    Executes hyperbolic similarity search over curriculum nodes in tangent space.
    Computes exact Poincaré hyperbolic distance d_B(u, w).
    """
    query_arr = np.asarray(req.query_vector, dtype=np.float64)
    if req.is_poincare_vector:
        norm_u = float(np.linalg.norm(query_arr))
        if norm_u >= 1.0:
            raise HTTPException(
                status_code=400,
                detail=f"Query vector norm ||u|| = {norm_u:.6f} >= 1.0 is outside the open Poincaré ball",
            )
        tangent_vec = poincare_adapter.log0(query_arr).tolist()
    else:
        tangent_vec = query_arr.tolist()

    query = VectorSearchQuery(
        query_vector=tangent_vec,
        top_k=req.top_k,
        curriculum_id=req.curriculum_id,
        min_bloom_level=req.min_bloom_level,
        max_bloom_level=req.max_bloom_level,
    )

    results = curriculum_store.search_tangent_vectors(query)
    return {
        "top_k": req.top_k,
        "result_count": len(results),
        "results": [
            {
                "concept_id": r.concept_id,
                "cosine_score": r.score,
                "scalar_norm": r.scalar_norm,
                "curriculum_id": r.curriculum_id,
                "bloom_level": r.bloom_level,
                "exact_hyperbolic_distance": r.exact_hyperbolic_distance,
            }
            for r in results
        ],
    }


@app.get("/api/v1/curriculum/nodes")
def list_curriculum_nodes(curriculum_id: Optional[str] = None) -> Dict[str, Any]:
    """Lists indexed curriculum concept nodes."""
    nodes = []
    for r in curriculum_store._memory_records.values():
        if curriculum_id and r.curriculum_id != curriculum_id:
            continue
        nodes.append(
            {
                "concept_id": r.concept_id,
                "curriculum_id": r.curriculum_id,
                "bloom_level": r.bloom_level,
                "scalar_norm": r.scalar_norm,
            }
        )
    return {
        "count": len(nodes),
        "nodes": nodes,
    }
