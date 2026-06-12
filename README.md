# Tech Stack Recommender

A sophisticated content-based AI recommendation system built using **TF-IDF weighting**, **Cosine Similarity**, and advanced skill gap analysis to match user skills with relevant tech career paths and personalized learning paths.

## Project Goal
Map a user's raw skills to specific job roles using pure algorithmic logic with advanced career insights, skill gap analysis, and learning path recommendations — no ML frameworks required.

## Core Concepts
- **Content-Based Filtering** — Match user profiles to job role profiles
- **TF-IDF** (Term Frequency–Inverse Document Frequency) — Weight skills by relevance
- **Cosine Similarity** — Find nearest matching career paths
- **Skill Gap Analysis** — Identify missing skills to reach target roles
- **Cold Start Problem Handling** — Detect and guide users with no matched skills

## Core Features

### 1. **Confidence Scoring**
- Weighted metric combining TF-IDF similarity (70%) and skill match ratio (30%)
- Visual progress bar representation for each recommendation

### 2. **Skill Gap Analysis**
- Shows matched skills vs. missing skills for each role
- Displays completeness percentage
- Lists missing skills to learn next

### 3. **Case-Insensitive Matching**
- Accept skill input in any case (PYTHON, python, Python all work)
- Intelligent display formatting with proper capitalization

### 4. **Smart Text Wrapping**
- Handles long skill lists with proper line wrapping
- Optimized terminal display formatting
- Professional output formatting

## Folder Structure
```
tech-stack-recommender/
│
├── data/
│   └── raw_skills.csv              # Dataset of job roles and skills
│
├── src/
│   ├── recommender.py              # Core recommendation pipeline
│   └── utils.py                    # TF-IDF, similarity, analysis helpers
│
├── main.py                         # Entry point & interactive UI
├── requirements.txt                # Dependencies
└── README.md
```

## How to Run

```bash
python main.py
```

### Interactive Usage

1. **Enter your skills** (comma-separated, minimum 3)
   ```
   Your skills: Python, SQL, Docker
   ```

2. **View recommendations** with match scores and confidence levels

3. **Choose from menu options:**
   - **Option 1**: View detailed skill gap analysis
   - **Option 2**: Start a new search
   - **Option 3**: Exit

### Menu Options Explained

- **Option 1 - Detailed Skill Gap Analysis**: Shows all 3 recommended roles with:
  - Skills you already have
  - Skills you need to acquire
  - Percentage completion for each role

- **Option 2 - Start a New Search**: Loop back to enter different skills without restarting the program

- **Option 3 - Exit**: Cleanly exit the application


## Algorithm Pipeline

### Step 1: Ingestion
- Load job roles and skills from CSV
- Normalize user input (lowercase, replace spaces with underscores)
- Build vocabulary from dataset

### Step 2: TF-IDF Scoring
- Compute Term Frequency for user skills
- Compute Inverse Document Frequency across all roles
- Build TF-IDF vectors for user and each role

### Step 3: Similarity Calculation
- Calculate Cosine Similarity between user vector and each role vector
- Combine with skill match ratio for confidence score
- Handle cold start (zero vector) case

### Step 4: Skill Analysis
- Perform gap analysis (matched vs. missing skills)
- Calculate skill completeness percentage
- Identify skills needed to reach each role

### Step 5: Ranking & Output
- Sort roles by similarity score (descending)
- Return top-N recommendations with full enrichment

## Cold Start Handling
If none of your entered skills match the dataset, the system will:
- Detect the cold start condition
- Display a helpful message
- Suggest example skills from the dataset
- Allow you to try again

## Requirements
- **Python 3.8+**
- No external dependencies (uses only standard library: `csv`, `math`, `collections`)

## Data Format

### CSV Structure (raw_skills.csv)
```csv
job_role,skills
Full Stack Developer,Python SQL Docker React HTML Git JavaScript Node
Backend Developer,Python SQL Docker APIs Databases Data_Structures Rest Git Algorithms Java
Data Scientist,Python SQL Machine_Learning NumPy Pandas Scikit_Learn Statistics
...
```

## What Works ✓

- ✓ Case-insensitive skill input matching
- ✓ TF-IDF scoring and Cosine Similarity calculations
- ✓ Confidence percentage display with visual progress bars
- ✓ Detailed skill gap analysis view
- ✓ Display of matched and missing skills
- ✓ Skill completeness percentage
- ✓ Loop through multiple searches
- ✓ Clean exit functionality
- ✓ Smart text wrapping for long output

## Author & Credits
Developed as part of **DecodeLabs Industrial Training (Task 3)** — Batch 2026

**Implementation:**
- Pure Python (no external dependencies)
- Efficient algorithms
- Comprehensive error handling
- User-friendly interface
- Clean & maintainable code