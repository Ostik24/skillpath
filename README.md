# SkillPath

**Created:** May 2025

SkillPath is a platform designed to help students uncover their professional direction by reflecting on the skills they already have. If you're studying in a technical or analytical field and feel unsure how your knowledge translates into real-world careers, SkillPath analyzes your current skill set, matches it to relevant professions, and shows you exactly what additional skills or experience you need to grow.

## Pipeline Architecture

The SkillPath pipeline follows a structured flow for generating personalized career recommendations:

### 1. Data Ingestion and Storage

**O*NET Data (Professions Database):**
- Raw profession data from O*NET is processed and encoded using Google Generative AI embeddings
- Encoded data is stored in `db_professions` (ChromaDB vector database)
- The database contains job titles and their alternate titles for semantic matching

**Coursera Data (Courses Database):**
- Course data from Coursera is encoded and stored in `db_courses` (planned/optional)
- This enables course recommendations based on skill gaps

### 2. Retrieval Component

- A **retriever** component queries both `db_professions` and `db_courses` databases
- Uses semantic similarity search to find relevant job titles and courses based on user skills
- Retrieves the top-k most similar matches from the vector databases

### 3. User Input and Prompt Generation

- User provides their skills and experience levels through the CV Builder interface
- The **prompt** component combines:
  - The user's query (their skills and experience)
  - Retrieved information from the retriever (similar job titles and courses)
- This creates a comprehensive context for the AI model

### 4. Output Generation

- The constructed prompt is fed into the **Gemini** model (Google Generative AI)
- Gemini generates personalized job title recommendations and career insights
- The output includes:
  - Suggested job titles matching the user's skills
  - Course recommendations to bridge skill gaps
  - Personalized career guidance

## How to Start the Application

### Prerequisites

- Python 3.10 or higher
- Google Generative AI API key

### Installation

1. **Clone the repository** (if applicable) or navigate to the project directory:
   ```bash
   cd /path/to/SkillPath
   ```

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**:
   Create a `.env` file in the project root with your Google Generative AI API key:
   ```
   API_KEY=your_google_generative_ai_api_key_here
   ```

5. **Initialize the database** (if not already present):
   - The application will automatically create the vector database on first run if `./database` doesn't exist
   - It uses the `onet_alternate_titles.json` file to populate the professions database

### Running the Application

Start the Streamlit application:

```bash
streamlit run main.py
```

The application will open in your default web browser at `http://localhost:8500`

### Usage

1. **Add Your Skills**: Navigate to the CV Builder page and add your skills with experience levels (Beginner, Intermediate, Advanced)
2. **View Results**: Click "See Results" to get personalized job title recommendations
3. **Explore Courses**: The system will suggest relevant courses to help you develop additional skills
4. **Save Results**: Save your recommendations for future reference

## Project Structure

```
SkillPath/
├── main.py                 # Main Streamlit application entry point
├── parser.py               # Data parsing utilities
├── requirements.txt        # Python dependencies
├── onet_alternate_titles.json  # O*NET profession data
├── database/               # ChromaDB vector database (auto-generated)
├── pages/
│   ├── cv.py              # CV Builder page
│   ├── results.py         # Results and recommendations page
│   ├── login.py           # User login page
│   ├── signup.py          # User signup page
│   └── profile.py         # User profile page
└── users.db               # SQLite database for user management
```

## Technologies Used

- **Streamlit**: Web application framework
- **ChromaDB**: Vector database for semantic search
- **Google Generative AI (Gemini)**: Embeddings and text generation
- **LangChain**: Framework for building LLM applications
- **SQLite**: User data storage

## Future Work

### CV Upload and Automatic Skill Extraction

Currently, users manually add their skills through a dropdown interface. A planned enhancement will streamline this process by allowing users to upload their CV/resume directly:

- **CV Upload Interface**: Users will be able to upload their CV in common formats (PDF, DOCX, TXT) through a file upload field
- **Automatic Parsing**: The system will use AI-powered document parsing (leveraging Gemini or similar models) to extract:
  - Technical skills mentioned in the CV
  - Work experience and projects
  - Education and certifications
  - Years of experience for each skill (inferred from work history)
- **Skill Matching**: Extracted skills will be automatically matched against the predefined skill database, with confidence scores
- **User Review**: Users can review, edit, and confirm the automatically extracted skills before proceeding to get recommendations
- **Experience Level Inference**: The system will attempt to infer experience levels (Beginner, Intermediate, Advanced) based on:
  - Duration of experience mentioned in the CV
  - Context and depth of skill usage
  - Project complexity and responsibilities

This feature will significantly reduce the manual effort required from users and improve the accuracy of skill assessment by leveraging the full context of their professional background.
