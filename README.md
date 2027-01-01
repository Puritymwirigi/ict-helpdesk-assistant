# ICT Help Desk Assistant

A working prototype that helps hospital staff solve common IT problems.

## Why I built it
I work as an ICT Officer in a hospital, where staff need quick help with everyday IT problems.

## What it does
- Takes a problem typed in everyday language
- Answers from written ICT guides, covering internet, printers, tablets, computers, passwords and the intercom
- Is instructed to refer the user to ICT when no guide fits
- Shows the closest guide by word matching if the AI is unavailable
- Shows how long each answer took
- Lets users tick the steps that worked, or "None of these worked", which tells them to call ICT
- Logs the guide used, response time and feedback, without saving the question

## How it improved
My first version matched words only, and missed "nothing comes out when I send a document".
The AI version picked the printer guide for the same question.

Testing also showed that the tick boxes did not appear when the answer wrote
"Printer not printing" instead of the file name. I fixed this with AI help, by
treating spaces and hyphens as the same.

## Built with
Python, Streamlit and the Gemini API, with AI help for coding.

## How to run it
```
pip install -r requirements.txt
$env:GEMINI_API_KEY="your-key"
python -m streamlit run app.py
```

## Current limitations and next steps
- A prototype, not yet used by hospital staff: next, a small trial with approval
- Full answers need internet: offline results are basic and can be wrong
- AI answers can be slow or mistaken: keep testing and improving the guides