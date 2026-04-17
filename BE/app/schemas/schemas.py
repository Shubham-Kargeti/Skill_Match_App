from pydantic import BaseModel, Field
from typing import List

class ResumeReport(BaseModel):
    result: str

class EvaluationSection(BaseModel):
    Score_Explanation_NonTechnical: str = Field(
        description="A short explanation (2-3 lines) for non-technical stakeholders explaining the match score provided externally."
    )
    Score_Explanation_Technical: str = Field(
        description="Explain the externally provided score STRICTLY using matched_skills and missing_skills. Do NOT introduce new factors."
    )
    Key_Matches: List[str] = Field(
        default_factory=list,
        description="Must EXACTLY match the provided matched_skills list. Do NOT rephrase, expand, or modify."
    )

    Key_Gaps: List[str] = Field(
        default_factory=list,
        description="Must EXACTLY match the provided missing_skills list. Do NOT rephrase, expand, or modify."
    )
    Recommendations: List[str] = Field(
        default_factory=list,
        description="Suggestions to improve based on missing_skills."
    )

class GrammarCheckSection(BaseModel):
    Grammatical_Errors: List[str] = Field(
        default_factory=list,
        description="A list of grammatical errors found in the resume. Each error should be identified with its location and a suggestion for correction."
    )
    Spelling_Mistakes: List[str] = Field(
        default_factory=list,
        description="A list of spelling mistakes found in the resume. Each mistake should include the incorrect word along with the suggested correction. For example, 'Teh -> The'."
    )
    Client_Names: List[str] = Field(
        default_factory=list,
        description="A list of client or company names identified in the resume."
    )

class ResumeAnalysisResponse(BaseModel):
    Evaluation: EvaluationSection
    Grammar_Check: GrammarCheckSection

class JDAnalysisResponse(BaseModel):
    sanitized_jd: str = Field(
        description="Job description text with sensitive or customer-identifiable information removed."
    )
    must_have_skills: List[str] = Field(
        description="List of all essential skills required for the job."
    )
    good_to_have_skills: List[str] = Field(
        description="List of all the optional or nice-to-have skills."
    )
    location: str = Field(
        description="Job location as mentioned in the JD (e.g., Remote, On-site, City name)."
    )
    duration: str = Field(
        description="Job duration in Months or years. Return 'No duration specified' if not available."
    )
    experience: str = Field(
        description="Experience requirements for the role, as stated in the JD (e.g., '2-5 years', '5+ years'). Return 'Not specified' if missing."
    )

class ShrinkSummaryResponse(BaseModel):
    sentences: List[str] = Field(
        ...,
        description="List of concise sentences summarizing key technologies, tools, skills, and domains."
    )

class SkillExtractionResponse(BaseModel):
    resume_skills: List[str] = Field(
        default_factory=list,
        description="List of explicit technical skills from resume. Lowercase, no duplicates."
    )
    jd_skills: List[str] = Field(
        default_factory=list,
        description="List of explicit technical skills from job description. Lowercase, no duplicates."
    )