# ICT Help Desk Assistant

A working prototype that helps hospital staff solve common IT problems and helps the ICT team track unsolved ones.

## Why I built it
I work as an ICT Officer in a hospital, where staff need quick help with everyday IT problems.

## Assistant page (app.py)
- Takes the user's name, department and problem
- Answers from written ICT guides, and is instructed to refer the user to ICT when none fits
- Shows the closest guide by word matching if the AI cannot respond
- Lets users tick the steps that worked, or "None of these worked"
- Creates a ticket when the user reports the problem unsolved

## ICT backlog page (ict.py)
- Shows each open ticket's problem, requester, department and time raised
- Records who solved it, the solution used and when
- Checks for new tickets every 5 seconds

Both pages have a live clock and a blue and white theme.

## How it improved
- Word matching missed "nothing comes out when I send a document"; the AI version picked the printer guide.
- Tick boxes did not appear when the guide name was written without hyphens. I fixed this with AI help.
- Answers were slow, so I switched to a lighter model.

## Built with
Python, Streamlit and the Gemini API, with AI help for coding.

## How to run it
```
pip install -r requirements.txt
$env:GEMINI_API_KEY="your-key"
python -m streamlit run app.py
```
For the backlog page, run `python -m streamlit run ict.py` in a second terminal.

## Data and privacy
Names, departments, feedback and unsolved problems are saved locally in CSV files, which are not uploaded to GitHub. Questions are sent to the Gemini API, so do not enter patient details.

## Limitations
- A prototype, not yet used by hospital staff
- No login on the backlog page
- CSV files are not suited to many users at once
- AI and offline answers can be wrong

## Next steps
- A database and logins
- Alerts for new tickets
- A small trial with approval