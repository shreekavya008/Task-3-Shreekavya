from src.utils import (
    load_dataset,
    compute_idf,
    compute_tfidf_vector,
    cosine_similarity,
    get_vocabulary,
    analyze_skill_gap,
    generate_learning_path,
    find_related_skills,
    calculate_confidence_score
)


def get_recommendations(user_skills, dataset_path, top_n=3):
    """
    Main recommendation function with advanced analysis.

    Pipeline:
    Step 1 - Ingestion      : Capture user skills & normalize
    Step 2 - Scoring        : Compute cosine similarity (TF-IDF weighted)
    Step 3 - Skill Analysis : Gap analysis & learning paths
    Step 4 - Sorting        : Rank results descending
    Step 5 - Filtering      : Return Top-N results with enrichment
    """

    # ── Step 1: Ingestion ──────────────────────────────────────────────
    dataset = load_dataset(dataset_path)
    vocabulary = get_vocabulary(dataset)
    idf = compute_idf(dataset)

    # Normalize user input to match dataset naming (spaces → underscores, lowercase)
    normalized_user_skills = [s.replace(" ", "_").lower() for s in user_skills]

    # Build user profile vector
    user_vector = compute_tfidf_vector(normalized_user_skills, idf, vocabulary)

    # Cold Start check
    if all(v == 0.0 for v in user_vector):
        print("\n⚠  Cold Start Detected: None of your skills matched our dataset.")
        print("   Try skills like: Python, SQL, Docker, AWS, Machine_Learning\n")
        return []

    # ── Step 2: Scoring ────────────────────────────────────────────────
    scored_roles = []
    for item in dataset:
        role_vector = compute_tfidf_vector(item['skills'], idf, vocabulary)
        score = cosine_similarity(user_vector, role_vector)
        matched = [s for s in normalized_user_skills if s in item['skills']]
        
        # ── Step 3: Skill Analysis ──────────────────────────────────────
        gap_analysis = analyze_skill_gap(normalized_user_skills, item['skills'])
        learning_path = generate_learning_path(
            normalized_user_skills, 
            item['skills'], 
            dataset
        )
        confidence = calculate_confidence_score(score, len(matched), len(item['skills']))
        
        scored_roles.append({
            'job_role': item['job_role'],
            'score': score,
            'confidence': confidence,
            'matched_skills': matched,
            'gap_analysis': gap_analysis,
            'learning_path': learning_path
        })

    # ── Step 4: Sorting ────────────────────────────────────────────────
    scored_roles.sort(key=lambda x: x['score'], reverse=True)

    # ── Step 5: Filtering ──────────────────────────────────────────────
    return scored_roles[:top_n]


def get_skill_insights(user_skills, dataset_path):
    """Get advanced insights about user's skill profile."""
    dataset = load_dataset(dataset_path)
    normalized = [s.replace(" ", "_") for s in user_skills]
    
    # Find related skills
    related_skills = find_related_skills(normalized, dataset, top_n=5)
    
    # Find all roles containing user skills
    covering_roles = []
    for item in dataset:
        matched = [s for s in normalized if s in item['skills']]
        if matched:
            covering_roles.append({
                'role': item['job_role'],
                'matched_count': len(matched)
            })
    
    covering_roles.sort(key=lambda x: x['matched_count'], reverse=True)
    
    return {
        'related_skills': related_skills,
        'roles_with_your_skills': covering_roles[:5],
        'skill_frequency': len(covering_roles)
    }
