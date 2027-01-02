# ICT Help Desk Assistant

A working prototype that helps hospital staff solve common IT problems.

## Why I built it
I work as an ICT Officer in a hospital, where staff need quick help with everyday IT problems.

## What it does
- Asks the user to choose a department and describe the problem
- Answers from written ICT guides
- Is instructed to refer the user to ICT when no guide fits
- Shows the closest guide by word matching if the AI is unavailable
- Sets a time limit on AI requests and shows how long each answer took
- Lets users tick the steps that worked, or "None of these worked"
- Logs the department, guide used, response time and feedback
- Saves unsolved problems as tickets for ICT follow-up
- Gives the ICT team a backlog page showing open and closed tickets, their department and age, with a "Mark fixed" button
- Has a blue and white design with a clear "Ask" button

## How it improved
- Word matching missed "nothing comes out when I send a document"; the AI version picked the printer guide.
- Tick boxes did not appear when the answer wrote the guide name without hyphens. I fixed this with AI help.
- Answers were slow, so I switched to a lighter model.

## Built with
Python, Streamlit and the Gemini API, with AI help for coding.

## How to run it
```
pip install -r requirements.txt
$env:GEMINI_API_KEY="your-key"
python -m streamlit run app.py
To open the ICT backlog page, run `python -m streamlit run ict.py` in a second terminal.
Set `GEMINI_API_KEY` again whenever you open a new terminal. Without it, the app shows basic offline guides.
```

## Limitations
- A prototype, not yet used by hospital staff
- Full answers need internet; offline results are basic and can be wrong
- AI answers can be mistaken

## Next steps
- A database and logins
- A small trial with approval