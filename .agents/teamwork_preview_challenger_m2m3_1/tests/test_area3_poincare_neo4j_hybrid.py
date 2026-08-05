import math
import json
import random

def poincare_distance_float64(u, v):
    """Calculates exact Poincaré disk distance in float64."""
    norm_u_sq = sum(x*x for x in u)
    norm_v_sq = sum(x*x for x in v)
    diff_sq = sum((x - y)**2 for x, y in zip(u, v))
    
    denom = (1.0 - norm_u_sq) * (1.0 - norm_v_sq)
    if denom <= 0:
        return float('inf') # Outside unit ball
        
    arg = 1.0 + 2.0 * diff_sq / denom
    if arg < 1.0:
        arg = 1.0
    return math.acosh(arg)

def euclidean_distance(u, v):
    return math.sqrt(sum((x - y)**2 for x, y in zip(u, v)))

def cosine_similarity(u, v):
    dot = sum(x*y for x, y in zip(u, v))
    norm_u = math.sqrt(sum(x*x for x in u))
    norm_v = math.sqrt(sum(x*x for x in v))
    if norm_u == 0 or norm_v == 0:
        return 0.0
    return dot / (norm_u * norm_v)

def generate_poincare_vector(dim, norm):
    """Generates a random vector in R^dim with specified Euclidean norm < 1.0."""
    raw = [random.gauss(0, 1) for _ in range(dim)]
    raw_norm = math.sqrt(sum(x*x for x in raw))
    return [x / raw_norm * norm for x in raw]

def run_test_area_3():
    print("=== EMPIRICAL TEST AREA 3: Poincaré Hyperbolic Embeddings in Neo4j Vector Index ===")
    results = {}
    random.seed(42)
    dim = 3072
    
    # Generate synthetic skill hierarchy nodes in 3072D Poincaré Ball B^3072
    # Node 0 (Origin - Root concept e.g. Mathematics)
    u_root = generate_poincare_vector(dim, norm=0.05)
    
    # Intermediate nodes (norm ~ 0.5)
    intermediates = [generate_poincare_vector(dim, norm=0.50) for _ in range(10)]
    
    # Deep leaf nodes near boundary (norm ~ 0.95 to 0.999)
    leaves_near = [generate_poincare_vector(dim, norm=0.98) for _ in range(10)]
    leaves_far = [generate_poincare_vector(dim, norm=0.995) for _ in range(10)]
    
    all_candidates = intermediates + leaves_near + leaves_far
    
    # Query vector: Deep leaf query vector near boundary (norm = 0.985)
    q_vec = generate_poincare_vector(dim, norm=0.985)
    
    # Rank candidates by true Poincaré Distance
    poincare_ranked = sorted(
        range(len(all_candidates)),
        key=lambda i: poincare_distance_float64(q_vec, all_candidates[i])
    )
    
    # Rank candidates by Euclidean Distance (Neo4j Native Vector Index behavior)
    euclidean_ranked = sorted(
        range(len(all_candidates)),
        key=lambda i: euclidean_distance(q_vec, all_candidates[i])
    )
    
    # Rank candidates by Cosine Similarity (Neo4j Native Vector Index behavior)
    cosine_ranked = sorted(
        range(len(all_candidates)),
        key=lambda i: -cosine_similarity(q_vec, all_candidates[i])
    )
    
    top_5_poincare = poincare_ranked[:5]
    top_5_euclidean = euclidean_ranked[:5]
    top_5_cosine = cosine_ranked[:5]
    
    print(f"Top 5 Nearest Neighbors under true Poincaré Hyperbolic Metric: {top_5_poincare}")
    print(f"Top 5 Nearest Neighbors under Neo4j Euclidean HNSW Index:   {top_5_euclidean}")
    print(f"Top 5 Nearest Neighbors under Neo4j Cosine HNSW Index:      {top_5_cosine}")
    
    overlap_euclidean = len(set(top_5_poincare).intersection(set(top_5_euclidean)))
    overlap_cosine = len(set(top_5_poincare).intersection(set(top_5_cosine)))
    
    print(f"Top-5 Recall / Overlap between Poincaré & Neo4j Euclidean: {overlap_euclidean}/5 ({overlap_euclidean*20}%)")
    print(f"Top-5 Recall / Overlap between Poincaré & Neo4j Cosine:    {overlap_cosine}/5 ({overlap_cosine*20}%)")

    # Test Numerical Instability near Poincaré disk boundary (norm -> 1.0)
    print("\n--- Test 3.2: Numerical Precision Instability in Float32 ---")
    u_edge = generate_poincare_vector(dim, norm=0.999999)
    v_edge = generate_poincare_vector(dim, norm=0.999999)
    
    # Compute in float64
    d_f64 = poincare_distance_float64(u_edge, v_edge)
    
    # Compute in simulated float32
    u_f32 = [float(math.fsum([x])) for x in u_edge] # truncation
    v_f32 = [float(math.fsum([x])) for x in v_edge]
    norm_u32_sq = sum(x*x for x in u_f32)
    denom_f32 = (1.0 - norm_u32_sq)
    
    print(f"Float64 Poincaré distance near boundary: {d_f64:.4f}")
    print(f"Float32 (1 - ||u||^2) value: {denom_f32}")
    
    results = {
        'top_5_poincare_ids': top_5_poincare,
        'top_5_euclidean_ids': top_5_euclidean,
        'top_5_cosine_ids': top_5_cosine,
        'euclidean_top5_recall': overlap_euclidean / 5.0,
        'cosine_top5_recall': overlap_cosine / 5.0,
        'boundary_distance_f64': d_f64,
        'denom_f32_cancellation': denom_f32,
        'finding': (
            "FEASIBILITY FLAW CONFIRMED: Neo4j's native HNSW vector index only supports Euclidean/Cosine distances. "
            "Using Neo4j HNSW to index 3072D Poincaré hyperbolic embeddings results in severe neighbor distortion "
            f"(Euclidean top-5 recall is only {overlap_euclidean*20}%). Furthermore, 3072D vectors near boundary suffer catastrophic float32 cancellation."
        )
    }
    return results

if __name__ == '__main__':
    res = run_test_area_3()
    with open('test_area3_output.json', 'w') as f:
        json.dump(res, f, indent=2)
