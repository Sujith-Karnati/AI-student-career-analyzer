# AI-Powered Student Career & Placement Readiness Analyzer

## 1. Project Overview

The AI-Powered Student Career & Placement Readiness Analyzer is a Generative AI application designed to analyze a student's academic background, technical skills, projects, certifications, internship experience, and career interests.

The application uses a Large Language Model (LLM) to generate personalized career guidance, identify skill gaps, recommend suitable job roles, and provide a structured learning roadmap.

## 2. Objectives

- Analyze student academic and technical profiles.
- Identify strengths and areas requiring improvement.
- Recommend suitable career and job roles.
- Generate personalized learning roadmaps.
- Provide interview preparation questions.
- Assess placement readiness when sufficient evidence is available.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| LangChain | LLM application development |
| Groq API | Large Language Model integration |
| Llama 3.3 70B | Language model |
| Pydantic | Structured output validation |
| Streamlit | User interface |
| python-dotenv | Environment variable management |

## 4. Project Architecture

Student Profile Input  
↓  
Streamlit User Interface  
↓  
Input Validation using Pydantic  
↓  
LangChain Prompt Template  
↓  
Groq LLM (Llama 3.3 70B)  
↓  
Pydantic Output Parser  
↓  
Career Assessment Results  
↓  
Career Guidance Dashboard

## 5. Key Features

- Student profile collection.
- Academic and technical skill analysis.
- Strength identification.
- Skill gap analysis.
- Recommended career roles.
- Placement readiness assessment.
- Personalized learning roadmap.
- Interview preparation questions.
- Structured AI-generated assessment.
- Input validation and error handling.

## 6. Project Structure

```text
student-career-analyzer/
│
├── models/
│   └── llm_config.py
│
├── parsers/
│   └── output_schemas.py
│
├── prompts/
│   ├── assessment_prompt.py
│   ├── career_prompt.py
│   ├── interview_prompt.py
│   ├── profile_prompt.py
│   ├── roadmap_prompt.py
│   └── skill_prompt.py
│
├── services/
│   ├── career_analyzer.py
│   └── profile_analyzer.py
│
├── tests/
│
├── utils/
│   └── validators.py
│
├── app.py
├── requirements.txt
├── .env
└── README.md
```

## 7. Installation and Setup

### Step 1: Clone the repository

```bash
git clone <your-github-repository-url>
cd student-career-analyzer
```

### Step 2: Create a virtual environment

```bash
python -m venv .venv
```

### Step 3: Activate the virtual environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 4: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Configure the API key

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

Replace the placeholder with your own Groq API key.

### Step 6: Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 8. Testing

Run the project tests using:

```bash
python -m unittest discover -s tests -v
```

The test suite covers profile validation, different student profiles, output schema validation, readiness score calculations, and end-to-end analysis.

## 9. Error Handling and Validation

The application includes validation and error handling for:

- Missing required information.
- Invalid student profile values.
- Invalid readiness scores.
- Structured output parsing errors.
- LLM and API failures.

Incomplete profiles are handled by identifying missing information and avoiding unsupported conclusions.

## 10. Security and Privacy

- API keys are stored in environment variables.
- The `.env` file is excluded from Git tracking.
- Generated student assessment data is excluded from Git tracking.
- Student information should not be shared publicly without permission.

## 11. Limitations

- AI-generated recommendations may require human review.
- Results depend on the accuracy and completeness of student-provided information.
- Placement readiness is an advisory assessment, not a guarantee of employment.
- A numerical readiness score is shown only when sufficient assessment evidence is available.

## 12. Future Enhancements

- Resume upload and analysis.
- Job description matching.
- Skill assessment quizzes.
- Personalized course recommendations.
- Career progress tracking.
- Integration with job portals.

## 13. Disclaimer

This application is developed for educational and career guidance purposes. Its recommendations should not be treated as guaranteed employment outcomes or as the sole basis for career or recruitment decisions.