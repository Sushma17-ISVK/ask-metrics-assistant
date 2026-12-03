# Ask-Your-Metrics Assistant (demo)

Ask a plain-English question and get the closest KPI definition.
**All definitions are invented for a fictional app.**

## How it works
1. Turns each definition and your question into TF-IDF word vectors
2. Returns the closest match by cosine similarity
3. Says it found nothing if the match is too weak

This is the retrieval step only. No LLM generates answers.

## Run it
    pip install -r requirements.txt
    python ask_metrics.py

## Limitations
Matches words, not meaning, so synonyms can fail. Only five definitions.

## Next steps
Use embeddings, add test questions to measure accuracy, and add an LLM to write answers.
