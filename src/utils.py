import csv
import math
import json
from collections import defaultdict
from datetime import datetime


def load_dataset(filepath):
    """Load job roles and their skills from CSV."""
    dataset = []
    with open(filepath, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            skills = [s.lower() for s in row['skills'].strip().split()]
            dataset.append({
                'job_role': row['job_role'].strip(),
                'skills': skills
            })
    return dataset


def build_skill_graph(dataset):
    """Build a graph of skill relationships based co-occurrence."""
    skill_pairs = defaultdict(int)
    for item in dataset:
        skills = item['skills']
        for i, skill1 in enumerate(skills):
            for skill2 in skills[i+1:]:
                pair = tuple(sorted([skill1, skill2]))
                skill_pairs[pair] += 1
    return skill_pairs


def find_related_skills(user_skills, dataset, top_n=5):
    """Find skills frequently paired with user's skills."""
    skill_graph = build_skill_graph(dataset)
    related = defaultdict(int)
    
    for user_skill in user_skills:
        for (s1, s2), count in skill_graph.items():
            if user_skill == s1:
                related[s2] += count
            elif user_skill == s2:
                related[s1] += count
    
    # Remove user's existing skills
    for skill in user_skills:
        related.pop(skill, None)
    
    sorted_related = sorted(related.items(), key=lambda x: x[1], reverse=True)
    return [skill for skill, _ in sorted_related[:top_n]]


def compute_tf(skill_list):
    """Compute Term Frequency for a list of skills."""
    tf = defaultdict(float)
    total = len(skill_list)
    for skill in skill_list:
        tf[skill] += 1
    for skill in tf:
        tf[skill] /= total
    return tf


def compute_idf(dataset):
    """Compute Inverse Document Frequency across all job roles."""
    num_docs = len(dataset)
    doc_freq = defaultdict(int)

    for item in dataset:
        unique_skills = set(item['skills'])
        for skill in unique_skills:
            doc_freq[skill] += 1

    idf = {}
    for skill, freq in doc_freq.items():
        idf[skill] = math.log(num_docs / freq)
    return idf


def compute_tfidf_vector(skill_list, idf, vocabulary):
    """Compute TF-IDF vector for a skill list over a fixed vocabulary."""
    tf = compute_tf(skill_list)
    vector = []
    for term in vocabulary:
        tfidf_score = tf.get(term, 0.0) * idf.get(term, 0.0)
        vector.append(tfidf_score)
    return vector


def cosine_similarity(vec_a, vec_b):
    """Compute cosine similarity between two vectors."""
    dot_product = sum(a * b for a, b in zip(vec_a, vec_b))
    magnitude_a = math.sqrt(sum(a ** 2 for a in vec_a))
    magnitude_b = math.sqrt(sum(b ** 2 for b in vec_b))

    if magnitude_a == 0 or magnitude_b == 0:
        return 0.0  # Handle cold start — zero vector

    return dot_product / (magnitude_a * magnitude_b)


def get_vocabulary(dataset):
    """Build a sorted vocabulary of all unique skills in the dataset."""
    vocab = set()
    for item in dataset:
        for skill in item['skills']:
            vocab.add(skill)
    return sorted(vocab)


def analyze_skill_gap(user_skills, role_skills):
    """Analyze what skills are missing to match a role."""
    user_set = set(user_skills)
    role_set = set(role_skills)
    
    missing = role_set - user_set
    matched = user_set & role_set
    
    return {
        'matched': list(matched),
        'missing': list(missing),
        'gap_percentage': (len(missing) / len(role_set) * 100) if role_set else 0
    }


def generate_learning_path(user_skills, target_role_skills, dataset):
    """Generate a learning path from current skills to target role."""
    user_set = set(user_skills)
    target_set = set(target_role_skills)
    missing = target_set - user_set
    
    # Find intermediate roles that share skills with both user and target
    intermediate_roles = []
    for item in dataset:
        role_skills = set(item['skills'])
        overlap_with_user = len(user_set & role_skills)
        overlap_with_target = len(target_set & role_skills)
        
        if overlap_with_user > 0 and overlap_with_target > 0 and overlap_with_target > 2:
            intermediate_roles.append({
                'role': item['job_role'],
                'shared_with_user': overlap_with_user,
                'shared_with_target': overlap_with_target
            })
    
    # Sort by affinity to target (most helpful first)
    intermediate_roles.sort(key=lambda x: x['shared_with_target'], reverse=True)
    
    return {
        'immediate_skills': list(missing)[:3],  # Top 3 to learn first
        'intermediate_roles': intermediate_roles[:2],  # Suggested career stepping stones
        'total_gap': len(missing)
    }


def export_recommendations(recommendations, user_skills, output_file="recommendations.json"):
    """Export recommendations to JSON file."""
    export_data = {
        'timestamp': datetime.now().isoformat(),
        'user_skills': user_skills,
        'recommendations': recommendations
    }
    
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(export_data, f, indent=2, ensure_ascii=False)
    
    return output_file


def calculate_confidence_score(score, matched_count, total_skills):
    """Calculate a confidence metric for the recommendation."""
    match_ratio = matched_count / total_skills if total_skills > 0 else 0
    # Weighted: 70% similarity, 30% skill match ratio
    confidence = (score * 0.7) + (match_ratio * 0.3)
    return round(confidence * 100, 2)
