# Educational Video Quiz Generator

Automatically generate comprehensive quizzes from educational video content using AI. This tool processes video transcripts and slide data to create pedagogically sound assessment questions.

## Features

- Generate multiple-choice quizzes from video transcripts and slides
- Powered by Groq's high-performance LLM API
- Customizable difficulty levels (easy, medium, hard, mixed)
- Includes timestamp and slide references
- Detailed explanations for each answer
- Easy configuration via environment variables

## Prerequisites

- Python 3.8 or higher
- Groq API key (get one at [console.groq.com](https://console.groq.com))

## Installation

### 1. Clone the Repository

```bash
git clone
cd quiz-generator
```

### 2. Create Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate it
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API Key

Create a `.env` file in the project root:

```bash
# Copy the template
cp .env.example .env

# Edit .env and add your API key
GROQ_API_KEY=your_actual_groq_api_key_here
```

## Usage

### Basic Usage

Place your `transcript.json` and `slides.json` files in the `data/` directory, then run:

```bash
python main.py
```

### Custom Options

```bash
# Specify custom file paths
python main.py --transcript path/to/transcript.json --slides path/to/slides.json

# Generate 15 questions with hard difficulty
python main.py --questions 15 --difficulty hard

# Custom output location
python main.py --output my_quiz.json

# Combine options
python main.py --transcript data/lesson1_transcript.json \
               --slides data/lesson1_slides.json \
               --questions 20 \
               --difficulty mixed \
               --output output/lesson1_quiz.json
```

### Command Line Arguments

| Argument       | Description                  | Default                      |
| -------------- | ---------------------------- | ---------------------------- |
| `--transcript` | Path to transcript JSON file | `data/transcript.json`       |
| `--slides`     | Path to slides JSON file     | `data/slides.json`           |
| `--output`     | Output path for quiz         | `output/quiz_TIMESTAMP.json` |
| `--questions`  | Number of questions          | `10`                         |
| `--difficulty` | Difficulty level             | `mixed`                      |

## Input File Format

### transcript.json

```json
[
  {
    "start": 0.0,
    "end": 14.0,
    "text": "Transcript text here..."
  }
]
```

### slides.json

```json
{
  "videoFile": "video.mp4",
  "totalSlides": 10,
  "slides": [
    {
      "imageFile": "slide_001.jpg",
      "startTime": "00:00:00",
      "endTime": "00:00:15",
      "extractedText": "Slide content..."
    }
  ]
}
```

## Output Format

The generated quiz JSON includes:

```json
{
  "quiz_metadata": {
    "title": "Quiz Title",
    "description": "Quiz description",
    "total_questions": 10,
    "difficulty": "mixed"
  },
  "questions": [
    {
      "question_number": 1,
      "question_text": "Question text?",
      "options": [
        { "id": "A", "text": "Option A" },
        { "id": "B", "text": "Option B" },
        { "id": "C", "text": "Option C" },
        { "id": "D", "text": "Option D" }
      ],
      "correct_answer": "A",
      "explanation": "Explanation...",
      "difficulty": "medium",
      "topic": "Topic covered",
      "reference": "00:05:30 or Slide 3"
    }
  ]
}
```

## Project Structure

```
quiz-generator/
├── .env                    # API keys (not in git)
├── .gitignore             # Git ignore rules
├── README.md              # This file
├── requirements.txt       # Python dependencies
├── config.py             # Configuration management
├── quiz_generator.py     # Core quiz generation logic
├── main.py               # CLI entry point
├── data/                 # Input data
│   ├── transcript.json
│   └── slides.json
└── output/               # Generated quizzes
    └── quiz_*.json
```
