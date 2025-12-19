from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def recommend_jobs(resume_text, jobs):
    job_texts = [job.description for job in jobs]

    vectorizer = TfidfVectorizer(stop_words='english')
    vectors = vectorizer.fit_transform([resume_text] + job_texts)

    similarities = cosine_similarity(vectors[0:1], vectors[1:]).flatten()

    recommendations = []
    for job, score in zip(jobs, similarities):
        recommendations.append({
            "job_id": job.id,
            "title": job.title,
            "score": round(score * 100, 2)
        })

    return sorted(recommendations, key=lambda x: x["score"], reverse=True)

def calculate_resume_score(recommendations):
    if not recommendations:
        return 0
    return sum(job['score'] for job in recommendations) / len(recommendations)
