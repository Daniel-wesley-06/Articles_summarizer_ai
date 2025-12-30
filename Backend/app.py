from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
import os
from model import summarize_text, bart_summarize, hybrid_summarize

# Load environment variables
load_dotenv()

app = Flask(__name__)
CORS(app)  # Enable CORS for frontend communication

@app.route('/summarize', methods=['POST'])
def summarize():
    try:
        data = request.get_json()
        
        # Extract parameters
        text = data.get('text', '')
        method = data.get('method', 'extractive')  # extractive or abstractive
        ratio = data.get('ratio', 1.2)
        max_length = data.get('max_length', 250)
        min_length = data.get('min_length', 100)
        
        if not text:
            return jsonify({'error': 'No text provided'}), 400
        
        # Generate summary based on method
        if method == 'extractive':
            summary = summarize_text(text, ratio=ratio)
            source_method = 'Extractive'
        elif method == 'abstractive':
            summary = bart_summarize(text, max_length=max_length, min_length=min_length)
            source_method = 'Abstractive (AI)'
        else:
            # Default to hybrid
            summary = hybrid_summarize(text, ratio=ratio, max_length=max_length, min_length=min_length)
            source_method = 'Hybrid'
        
        return jsonify({
            'summary': summary,
            'source_method': source_method,
            'original_length': len(text),
            'summary_length': len(summary)
        })
    
    except Exception as e:
        print(f"Error: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok', 'message': 'Backend is running'})

if __name__ == '__main__':
    print("🚀 Starting Flask backend on http://localhost:8000")
    print(f"✅ HuggingFace Token loaded: {'Yes' if os.environ.get('HF_TOKEN') else 'No'}")
    app.run(debug=True, port=8000)
