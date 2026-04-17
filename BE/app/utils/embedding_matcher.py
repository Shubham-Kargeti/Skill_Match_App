from openai import OpenAI
import numpy as np

client = OpenAI()


def get_embeddings_batch(texts):
    if not texts:
        return []

    response = client.embeddings.create(
        model="text-embedding-3-small",
        input=texts
    )
    return [np.array(d.embedding) for d in response.data]


def cosine_similarity(vec1, vec2):
    denom = (np.linalg.norm(vec1) * np.linalg.norm(vec2))
    if denom == 0:
        return 0
    return np.dot(vec1, vec2) / denom


def semantic_match(resume_skills, jd_skills, threshold=0.78):
    # -------- Deduplicate --------
    resume_skills = list(set(resume_skills))
    jd_skills = list(set(jd_skills))

    resume_set = set(resume_skills)
    jd_set = set(jd_skills)

    # -------- Exact match (fast path) --------
    exact_matches = resume_set & jd_set
    matched = set(exact_matches)

    # Remove exact matches from embedding step
    jd_remaining = list(jd_set - exact_matches)
    resume_remaining = list(resume_set - exact_matches)

    match_details = []

    # -------- Semantic matching --------
    if jd_remaining and resume_remaining:
        resume_vecs = get_embeddings_batch(resume_remaining)
        jd_vecs = get_embeddings_batch(jd_remaining)

        resume_map = dict(zip(resume_remaining, resume_vecs))
        jd_map = dict(zip(jd_remaining, jd_vecs))

        for jd_skill, jd_vec in jd_map.items():
            best_match = None
            best_score = 0

            for res_skill, res_vec in resume_map.items():
                sim = cosine_similarity(jd_vec, res_vec)

                if sim > best_score:
                    best_score = sim
                    best_match = res_skill

            if best_score >= threshold:
                matched.add(jd_skill)

                match_details.append({
                    "jd_skill": jd_skill,
                    "matched_with": best_match,
                    "similarity": round(best_score, 3)
                })

    # -------- Missing + Score --------
    missing = jd_set - matched

    score = (len(matched) / len(jd_set)) * 10 if jd_set else 0

    return round(score, 2), list(matched), list(missing), match_details