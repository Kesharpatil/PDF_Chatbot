# Personal PDF Chatbot

## Setup (Python 3.10 or newer)

    pip install -r requirements.txt

Install Ollama from https://ollama.com, then:

    ollama pull llama3.2

The embedding model downloads automatically on first run. After that, everything runs on your computer.

## Use

    python ragchat.py index mynotes.pdf --size 300 --overlap 50
    python ragchat.py ask

`python ragchat.py ask --show` prints the retrieved chunks without calling the model. Use it to see whether a wrong answer came from retrieval or from the model.

To use another OpenAI-compatible service, set `LLM_URL` (full chat completions address), `LLM_MODEL` and `LLM_API_KEY`. The retrieved excerpts are then sent to that service.

## Test with ten questions

Try the sample first:

    python make_sample.py
    python evaluate.py sample_manual.pdf questions.json --sizes 40 120 -k 2 --answers

Then copy `questions.json`, write ten questions about your own PDF, and run:

    python evaluate.py mynotes.pdf my_questions.json --sizes 150 500 --answers

`answer` should be a short phrase that a correct reply must contain. The check is plain text matching, so read any "NO" yourself before counting it as wrong.

Also ask something the PDF does not cover. The reply should be "I can't find that in the document." Small models do not always obey this.

## Limits

- Scanned PDFs need OCR first (for example `ocrmypdf in.pdf out.pdf`).
- Tables and two-column layouts may extract in the wrong order.
- Page numbers count PDF pages from 1, which may differ from printed page numbers. A chunk that crosses a page break shows a range.
- A page citation shows which excerpt the model pointed to. It does not prove the excerpt supports the claim.
- Re-run `index` after changing the PDF or chunk settings.
