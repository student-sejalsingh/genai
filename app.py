from flask import Flask, render_template, request, jsonify, session
from google import genai
import json
import os
import time
from datetime import datetime, timedelta

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'student-ai-app-secret-key-2025')

# SECURITY: Use environment variables for API keys
# GEMINI_API_KEY = "AIzaSyAzeOv1vMOeDM2jpqbeFez7TyTTb8m7Zfk"
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "YOUR_API_KEY_HERE")
client = genai.Client(api_key=GEMINI_API_KEY)

MODEL_NAME = 'gemini-2.0-flash'

# In-memory progress tracking (resets on server restart)
# For production, use a database
progress_data = {
    'pyq_analyzed': [],
    'notes_summarized': [],
    'flashcards_created': [],
    'total_stats': {
        'total_pyq': 0,
        'total_notes': 0,
        'total_flashcards': 0
    }
}


def update_progress(category):
    """Update progress statistics"""
    if category == 'pyq':
        progress_data['total_stats']['total_pyq'] += 1
    elif category == 'notes':
        progress_data['total_stats']['total_notes'] += 1
    elif category == 'flashcards':
        progress_data['total_stats']['total_flashcards'] += 1


def generate_with_retry(prompt, max_retries=3):
    """Generate content with retry logic for rate limits"""
    for attempt in range(max_retries):
        try:
            response = client.models.generate_content(model=MODEL_NAME, contents=prompt)
            return response.text
        except Exception as e:
            # Check for rate limit (429)
            if '429' in str(e) or 'RESOURCE_EXHAUSTED' in str(e):
                if attempt < max_retries - 1:
                    wait_time = (attempt + 1) * 10
                    time.sleep(wait_time)
                    continue
            raise e
    raise Exception("Max retries exceeded. Please try again later.")


# ==================== Page Routes ====================

@app.route('/')
def index():
    return render_template('index.html')


@app.route('/pyq-summarizer')
def pyq_summarizer():
    return render_template('pyq_summarizer.html')


@app.route('/note-summarizer')
def note_summarizer():
    return render_template('note_summarizer.html')


@app.route('/flashcards')
def flashcards():
    return render_template('flashcards.html')


@app.route('/progress')
def progress():
    return render_template('progress.html')


# ==================== API Routes ====================

@app.route('/api/summarize-pyq', methods=['POST'])
def summarize_pyq():
    try:
        data = request.json
        text = data.get('text', '')
        subject = data.get('subject', 'General')
        
        if not text.strip():
            return jsonify({'success': False, 'error': 'Please provide a question to analyze.'})
        
        prompt = f"""You are an expert educational assistant. Analyze the following Previous Year Question (PYQ) for a {subject} exam.

Question:
{text}

Provide a comprehensive analysis including:

## 📋 Question Summary
Briefly explain what the question is asking.

## 🎯 Key Topics Covered
List the main topics and concepts this question tests.

## 📊 Difficulty Level
Rate the difficulty (Easy/Medium/Hard) and explain why.

## 💡 Approach to Solve
Step-by-step approach to answer this question effectively.

## ⚠️ Common Mistakes to Avoid
List common errors students make with this type of question.

## 📚 Related Topics to Study
Suggest related topics that might also appear in exams.

## ⏱️ Estimated Time
Suggest how much time should be allocated for this question in an exam.

Format your response in clear Markdown with the emoji headings as shown above."""

        response_text = generate_with_retry(prompt)
        
        # Update progress
        update_progress('pyq')
        progress_data['pyq_analyzed'].append({
            'subject': subject,
            'preview': text[:100] + '...' if len(text) > 100 else text,
            'timestamp': datetime.now().isoformat()
        })
        
        return jsonify({'success': True, 'summary': response_text})
    except Exception as e:
        return jsonify({'success': False, 'error': f"Processing Error: {str(e)}"})


@app.route('/api/summarize-notes', methods=['POST'])
def summarize_notes():
    try:
        data = request.json
        text = data.get('text', '')
        summary_type = data.get('type', 'concise')
        
        if not text.strip():
            return jsonify({'success': False, 'error': 'Please provide notes to summarize.'})
        
        if summary_type == 'concise':
            format_instruction = """Create a brief, bullet-point summary with:
- Key concepts (3-5 main points)
- Important definitions
- Quick memory hooks or mnemonics"""
        elif summary_type == 'detailed':
            format_instruction = """Create a comprehensive summary with:
- Detailed explanation of each concept
- Examples and applications
- Connections between topics
- Study tips for each section"""
        else:  # mindmap
            format_instruction = """Create a text-based mind map structure with:
- Central topic at the top
- Main branches with key concepts
- Sub-branches with details
- Use indentation and symbols (├─, └─, │) to show hierarchy"""
        
        prompt = f"""You are an expert study assistant. Summarize the following notes.

Notes:
{text}

{format_instruction}

## 📝 Summary

(Your summary here)

## 🔑 Key Terms & Definitions

(List important terms with brief definitions)

## 🧠 Memory Hooks

(Provide mnemonics, acronyms, or memory tricks to remember key points)

## ❓ Potential Exam Questions

(Suggest 2-3 questions that might be asked from this content)

Format your response in clear Markdown."""

        response_text = generate_with_retry(prompt)
        
        # Update progress
        update_progress('notes')
        progress_data['notes_summarized'].append({
            'type': summary_type,
            'preview': text[:100] + '...' if len(text) > 100 else text,
            'timestamp': datetime.now().isoformat()
        })
        
        return jsonify({'success': True, 'summary': response_text})
    except Exception as e:
        return jsonify({'success': False, 'error': f"Processing Error: {str(e)}"})


@app.route('/api/generate-flashcards', methods=['POST'])
def generate_flashcards():
    try:
        data = request.json
        content = data.get('text', '')
        num_cards = data.get('count', 10)
        difficulty = data.get('difficulty', 'medium')
        
        if not content.strip():
            return jsonify({'success': False, 'error': 'Please provide content to generate flashcards.'})
        
        difficulty_instruction = ""
        if difficulty == 'easy':
            difficulty_instruction = "Make questions straightforward and focus on basic recall."
        elif difficulty == 'hard':
            difficulty_instruction = "Make questions challenging, requiring deep understanding and application."
        elif difficulty == 'mixed':
            difficulty_instruction = "Create a mix of easy, medium, and hard questions."
        else:
            difficulty_instruction = "Create moderately challenging questions that test understanding."
        
        prompt = f"""You are an expert educator. Create exactly {num_cards} educational flashcards from the following content.

Content:
{content}

{difficulty_instruction}

IMPORTANT: Return ONLY valid JSON in this exact format (no markdown, no extra text):
{{
    "flashcards": [
        {{
            "front": "Question or term here",
            "back": "Answer or definition here",
            "hint": "A helpful hint or clue",
            "difficulty": "easy|medium|hard"
        }}
    ]
}}

Make sure:
1. Questions are clear and specific
2. Answers are concise but complete
3. Hints provide useful clues without giving away the answer
4. Each flashcard covers a different concept from the content
5. Return ONLY the JSON, nothing else"""

        response_text = generate_with_retry(prompt)
        
        # Clean JSON from potential markdown formatting
        clean_json = response_text.strip()
        if clean_json.startswith('```json'):
            clean_json = clean_json[7:]
        if clean_json.startswith('```'):
            clean_json = clean_json[3:]
        if clean_json.endswith('```'):
            clean_json = clean_json[:-3]
        clean_json = clean_json.strip()
        
        flashcards_data = json.loads(clean_json)
        
        # Update progress
        update_progress('flashcards')
        progress_data['flashcards_created'].append({
            'count': num_cards,
            'difficulty': difficulty,
            'timestamp': datetime.now().isoformat()
        })
        
        return jsonify({'success': True, 'flashcards': flashcards_data['flashcards']})
    except json.JSONDecodeError as e:
        return jsonify({'success': False, 'error': f"Failed to parse AI response. Please try again."})
    except Exception as e:
        return jsonify({'success': False, 'error': f"Processing Error: {str(e)}"})


@app.route('/api/progress-data', methods=['GET'])
def get_progress_data():
    """Return progress data for the dashboard"""
    # Generate labels for the last 7 days
    labels = []
    pyq_data = []
    notes_data = []
    flashcards_data = []
    
    for i in range(6, -1, -1):
        date = datetime.now() - timedelta(days=i)
        labels.append(date.strftime('%a'))
        
        # Count activities for each day
        date_str = date.strftime('%Y-%m-%d')
        
        pyq_count = sum(1 for item in progress_data['pyq_analyzed'] 
                       if item['timestamp'].startswith(date_str))
        notes_count = sum(1 for item in progress_data['notes_summarized'] 
                         if item['timestamp'].startswith(date_str))
        flashcards_count = sum(1 for item in progress_data['flashcards_created'] 
                              if item['timestamp'].startswith(date_str))
        
        pyq_data.append(pyq_count)
        notes_data.append(notes_count)
        flashcards_data.append(flashcards_count)
    
    # Get recent activities (last 5 of each type)
    recent_pyq = progress_data['pyq_analyzed'][-5:][::-1]
    recent_notes = progress_data['notes_summarized'][-5:][::-1]
    recent_flashcards = progress_data['flashcards_created'][-5:][::-1]
    
    return jsonify({
        'total_stats': progress_data['total_stats'],
        'labels': labels,
        'pyq_data': pyq_data,
        'notes_data': notes_data,
        'flashcards_data': flashcards_data,
        'recent_activity': {
            'pyq': recent_pyq,
            'notes': recent_notes,
            'flashcards': recent_flashcards
        }
    })


if __name__ == '__main__':
    app.run(debug=True, port=5000)