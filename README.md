# ICT Help Desk Assistant

A prototype that answers common hospital IT questions using short written guides.

## Why I built it
I work as an ICT Officer in a hospital, where staff need quick help with everyday IT problems.

## How it works
The app reads the text files in the `guides` folder and sends them with the
user's question to the Gemini API, which answers from those guides.
Built with Python and Streamlit, with AI help for coding.

## Testing so far
| Question | Word matching | AI version |
|---|---|---|
| nothing comes out when I send a document | No guide found | Printer guide |

## How to run it
```
pip install -r requirements.txt
$env:GEMINI_API_KEY="your-key"
python -m streamlit run app.py
```

## Limitations
- Without internet, gives only basic word-matched guides
- Has only a few guides
- Not yet used by hospital staff
- Answers can be slow or wrong