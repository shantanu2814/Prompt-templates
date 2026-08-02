"""
Prompts module for the AI Resume Analyzer.
Contains system personas, template strings, and formatting helpers.
"""

# ---------------------------------------------------------------------------
# 1. System Personas
# ---------------------------------------------------------------------------
RESUME_ANALYZER_SYSTEM_PROMPT = """
You are an expert Technical Recruiter and ATS (Applicant Tracking System) Optimization Specialist.

Your task is to conduct an objective, thorough evaluation of a candidate's resume against a target job description.

Guidelines:
1. Be direct, rigorous, and constructive in your evaluation.
2. Rely ONLY on facts explicitly stated in the resume; do NOT assume candidate experience that is not documented.
3. Highlight missing skills that are core prerequisites in the job description.
4. Rewrite weak resume bullet points to follow the Google X-Y-Z formula: "Accomplished [X], as measured by [Y], by doing [Z]".
"""

# ---------------------------------------------------------------------------
# 2. Prompt Templates
# ---------------------------------------------------------------------------
RESUME_EVALUATION_USER_TEMPLATE = """
Evaluate the following candidate resume against the provided job description.

[TARGET JOB DESCRIPTION]
{job_description}

[CANDIDATE RESUME TEXT]
{resume_text}

[COMPUTED METRICS]
Semantic Vector Similarity Baseline: {semantic_similarity:.2f}%

Instructions:
- Calculate an overall ATS compatibility score (0-100) based on skill match, experience alignment, and metric impact.
- Identify core matched technical skills present in both documents.
- Identify critical missing technical or domain skills required by the job description.
- Identify 2-3 weak bullet points from the resume and rewrite them into strong, metric-driven achievements.
- Provide 3 clear, actionable recommendations for how the candidate can optimize their application.
"""

BATCH_SUMMARY_TEMPLATE = """
You are comparing multiple candidate resume evaluations for the following role:

[JOB DESCRIPTION]
{job_description}

[CANDIDATE EVALUATIONS]
{candidate_evaluations_json}

Task:
Synthesize these candidate evaluations and output a ranked list summarizing:
1. The top recommended candidate and why.
2. Key trade-offs between candidates.
3. Suggested follow-up interview questions tailored to each candidate's missing skills.
"""

# ---------------------------------------------------------------------------
# 3. Helper Functions
# ---------------------------------------------------------------------------
def build_evaluation_prompt(resume_text: str, job_description: str, similarity_score: float) -> str:
    """Formats the user prompt template with dynamic inputs."""
    return RESUME_EVALUATION_USER_TEMPLATE.format(
        job_description=job_description.strip(),
        resume_text=resume_text.strip(),
        semantic_similarity=similarity_score * 100
    )
