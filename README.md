# SmartSummarize - Text Summarization Application

A simple and elegant text summarization application with a beautiful frontend and Flask backend.

## Features

- **Extractive Summarization**: Fast, keyword-based summarization
- **Abstractive Summarization**: AI-powered human-like summaries using HuggingFace models
- **Hybrid Mode**: Combines both approaches for best results
- Beautiful, modern UI with glassmorphism design

## Project Structure

```
genaipro/
├── Backend/
│   ├── .env                 # HuggingFace API token
│   ├── app.py              # Flask server
│   ├── model.py            # Summarization models
│   └── requirements.txt    # Python dependencies
└── Frontend/
    ├── index.html          # Landing page
    ├── summarizer.html     # Main app interface
    ├── script.js           # Frontend logic
    └── styles.css          # Styling
```

## Setup Instructions

### 1. Backend Setup

```bash
# Navigate to Backend folder
cd Backend

# Install dependencies
pip install -r requirements.txt

# Run the Flask server
python app.py
```

The backend will start on `http://localhost:8000`

### 2. Frontend Setup

Simply open `Frontend/summarizer.html` in your web browser, or use a local server:

```bash
# Navigate to Frontend folder
cd Frontend

# Option 1: Using Python's built-in server
python -m http.server 3000

# Option 2: Using Node.js http-server
npx http-server -p 3000
```

Then open `http://localhost:3000/summarizer.html` in your browser.

## Usage

1. **Start the backend** (must be running first):
   ```bash
   cd Backend
   python app.py
   ```

2. **Open the frontend** in your browser:
   - Direct: Open `Frontend/summarizer.html`
   - Or via local server: `http://localhost:3000/summarizer.html`

3. **Paste your text** in the left panel

4. **Select summarization method**:
   - Extractive (fast)
   - Abstractive (human-like, requires HuggingFace token)

5. **Click "Summarize"** and view results on the right

## API Endpoints

### POST /summarize
Generates a summary of the provided text.

**Request:**
```json
{
  "text": "Your long text here...",
  "method": "extractive",  // or "abstractive"
  "ratio": 1.2,
  "max_length": 250,
  "min_length": 100
}
```

**Response:**
```json
{
  "summary": "Generated summary...",
  "source_method": "Extractive",
  "original_length": 1500,
  "summary_length": 300
}
```

### GET /health
Check if the backend is running.

## Environment Variables

Create a `.env` file in the `Backend` folder:

```
HF_TOKEN=your_huggingface_token_here
```

Get your token from [HuggingFace](https://huggingface.co/settings/tokens)

## Technologies Used

- **Backend**: Flask, NLTK, HuggingFace API
- **Frontend**: Vanilla HTML/CSS/JavaScript
- **Styling**: Modern glassmorphism design with Inter font

## Troubleshooting

**CORS errors**: Make sure `flask-cors` is installed and the backend is running.

**HuggingFace API errors**: Verify your token in `.env` file is valid.

**Port conflicts**: Change the port in `app.py` (default: 8000) or frontend server (default: 3000).

## License

MIT
