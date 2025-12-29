# 🎓 Student AI Assistant

An AI-powered study companion built with Flask and Google's Gemini AI. This web application helps students study more effectively by summarizing notes, analyzing previous year questions, generating flashcards, and tracking learning progress.

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-3.0+-green.svg)
![Gemini](https://img.shields.io/badge/Google-Gemini%20AI-orange.svg)

## ✨ Features

### 📝 PYQ Summarizer
Analyze Previous Year Questions to understand:
- Key topics and concepts tested
- Difficulty level assessment
- Step-by-step solving approach
- Common mistakes to avoid
- Related topics to study
- Estimated time allocation

### 📚 Note Summarizer
Transform lengthy notes into digestible formats:
- **Concise**: Bullet-point summaries with key concepts
- **Detailed**: Comprehensive explanations with examples
- **Mind Map**: Hierarchical text-based visualization

### 🃏 AI Flashcards
Generate smart flashcards for active recall:
- Customizable number of cards (5-20)
- Difficulty levels (Easy, Medium, Hard, Mixed)
- Interactive flip animation
- Hints for each card
- Shuffle and navigation controls
- Keyboard shortcuts support

### 📊 Progress Tracking
Monitor your study habits with:
- Total statistics dashboard
- Weekly activity charts
- Activity distribution pie chart
- Recent activity timeline

## 🚀 Getting Started

### Prerequisites
- Python 3.10 or higher
- A Google Gemini API key ([Get one here](https://aistudio.google.com/apikey))

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd student_ai_app
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv .venv
   
   # Windows
   .venv\Scripts\activate
   
   # macOS/Linux
   source .venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   
   Create a `.env` file or set the environment variable:
   
   ```bash
   # Windows (CMD)
   set GEMINI_API_KEY=your_api_key_here
   
   # Windows (PowerShell)
   $env:GEMINI_API_KEY="your_api_key_here"
   
   # macOS/Linux/Git Bash
   export GEMINI_API_KEY="your_api_key_here"
   ```

5. **Run the application**
   ```bash
   python app.py
   ```

6. **Open in browser**
   
   Navigate to [http://localhost:5000](http://localhost:5000)

## 📁 Project Structure

```
student_ai_app/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── README.md             # This file
└── templates/
    ├── base.html         # Base template with navbar & styles
    ├── index.html        # Home page
    ├── pyq_summarizer.html    # PYQ analysis page
    ├── note_summarizer.html   # Note summarization page
    ├── flashcards.html        # Flashcard generator page
    └── progress.html          # Progress dashboard
```

## 🔧 Configuration

| Environment Variable | Description | Default |
|---------------------|-------------|---------|
| `GEMINI_API_KEY` | Your Google Gemini API key | Required |
| `SECRET_KEY` | Flask session secret key | Auto-generated |

## 🛠️ Tech Stack

- **Backend**: Flask (Python)
- **AI**: Google Gemini 2.0 Flash
- **Frontend**: HTML5, CSS3, JavaScript
- **UI Framework**: Bootstrap 5
- **Charts**: Chart.js
- **Markdown**: Marked.js

## 📡 API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Home page |
| `/pyq-summarizer` | GET | PYQ analysis page |
| `/note-summarizer` | GET | Note summarization page |
| `/flashcards` | GET | Flashcard generator page |
| `/progress` | GET | Progress dashboard |
| `/api/summarize-pyq` | POST | Analyze a PYQ |
| `/api/summarize-notes` | POST | Summarize notes |
| `/api/generate-flashcards` | POST | Generate flashcards |
| `/api/progress-data` | GET | Get progress statistics |

## ⌨️ Keyboard Shortcuts (Flashcards)

| Key | Action |
|-----|--------|
| `←` Arrow Left | Previous card |
| `→` Arrow Right | Next card |
| `Space` or `Enter` | Flip card |

## 🔒 Security Notes

- Never commit your API key to version control
- Use environment variables for sensitive data
- The app uses Flask's session for progress tracking (resets on server restart)
- For production, use a proper database and WSGI server

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 🙏 Acknowledgments

- [Google Gemini AI](https://deepmind.google/technologies/gemini/) for powering the AI features
- [Bootstrap](https://getbootstrap.com/) for the responsive UI components
- [Chart.js](https://www.chartjs.org/) for beautiful charts

---

<p align="center">Made with ❤️ for students everywhere</p>
