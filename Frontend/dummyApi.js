
(function () {
  const API_BASE_URL = 'http://localhost:8000';

  // Simple fallback extractive summarization for when the API is not available
  function fallbackSummary(text, maxLength = 200) {
    if (!text) return '';
    const sentences = text.match(/[^.!?]+[.!?]?/g)?.map(s => s.trim()).filter(Boolean) || [text.trim()];
    if (!sentences.length) return text.substring(0, maxLength) + (text.length > maxLength ? '...' : '');
    
    // Return first few sentences that fit within maxLength
    let result = '';
    for (const sentence of sentences) {
      if ((result.length + sentence.length) > maxLength) break;
      result += (result ? ' ' : '') + sentence;
    }
    return result || (text.substring(0, maxLength) + '...');
  }

  // Public API: makes actual API calls to the FastAPI backend
  window.summarize = async function ({ text = "", mode = "hybrid", options = {} } = {}) {
    const trimmed = (text || "").trim();
    if (!trimmed) {
      return { summary: "No input text provided.", type: mode };
    }

    try {
      const response = await fetch(`${API_BASE_URL}/summarize`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          text: trimmed,
          mode: mode,
          ratio: options.ratio || 1.2
        })
      });

      if (!response.ok) {
        const error = await response.json().catch(() => ({}));
        console.error('API Error:', error);
        throw new Error(error.detail || 'Failed to generate summary');
      }

      return await response.json();
    } catch (error) {
      console.error('Error calling summarization API:', error);
      // Fallback to a simple truncation if API call fails
      const fallback = fallbackSummary(trimmed, 300);
      return {
        summary: `[Fallback] ${fallback}`,
        type: 'fallback',
        error: error.message
      };
    }
  };
})();
