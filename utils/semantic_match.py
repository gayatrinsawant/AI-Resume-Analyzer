from sentence_transformers import SentenceTransformer
from sentence_transformers.util import cos_sim

# Load model once
model = SentenceTransformer("all-MiniLM-L6-v2")

def semantic_similarity(resume_text, job_description):
    resume_embedding = model.encode(
        resume_text,
        convert_to_tensor=True
    )

    job_embedding = model.encode(
        job_description,
        convert_to_tensor=True
    )

    similarity = cos_sim(
        resume_embedding,
        job_embedding
    )

    return float(similarity[0][0])