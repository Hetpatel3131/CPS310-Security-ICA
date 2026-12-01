# Campus Event Registration Manager

Starter project for the CPS 310 Security & Privacy in-class activity.

## What the program does

The command-line application allows a user to:

- enter basic registration information
- choose a campus event
- select the number of seats
- optionally enter a check-in code
- save the registration to a JSON file
- optionally check whether an event host responds to a ping

## Important

This starter intentionally contains security and privacy problems.

Do not treat the existing implementation as a model of secure software.
The purpose of the activity is to investigate the project using developer
judgment, Bandit, pip-audit, CodeQL, and Dependabot, then make appropriate fixes.

## Run the tests

```powershell
python -m pytest -v
```

## Run the application

```powershell
python app.py
```
