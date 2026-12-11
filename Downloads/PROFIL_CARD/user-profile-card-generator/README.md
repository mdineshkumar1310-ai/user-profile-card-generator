# User Profile Card Generator

A small Flask web app. You fill in a name, bio and image URL; JavaScript sends them as JSON to `POST /profile`; Flask validates them; the page builds a profile card from the server's JSON response.

## Features
- Server-side validation (never relies on the browser alone)
- Live bio character counter (max 300) and inline error hints
- Loading, success and error messages
- Safe rendering: user text is set with `textContent`, never `innerHTML`, so `<b>hi</b>` shows as literal text
- Fallback avatar (first letter of the name) if the image fails to load
- Responsive layout for desktop and mobile

## Technologies
Python 3, Flask, HTML, CSS, JavaScript (Fetch API), `unittest`

## Prerequisites
- Python 3.9+ (tick "Add Python to PATH" when installing)
- VS Code with the Python extension

## Setup (Windows + VS Code)
1. Open VS Code → **File → Open Folder** → choose `user-profile-card-generator`.
2. Open a terminal: **Terminal → New Terminal**.
3. Create and activate a virtual environment:
   ```
   python -m venv venv
   venv\Scripts\activate
   ```
   If PowerShell blocks activation, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` and activate again.
4. Select the interpreter: `Ctrl+Shift+P` → **Python: Select Interpreter** → pick the one inside `venv`.
5. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
6. Run the app:
   ```
   python app.py
   ```
7. Open **http://127.0.0.1:5000** in your browser. Stop the server with `Ctrl+C`.

## Run the tests
```
python -m unittest -v
```
The tests need no internet or external services.

## API
`POST /profile` with `Content-Type: application/json`

Request:
```json
{ "name": "Asha Verma", "bio": "Engineering student.", "image_url": "https://example.com/photo.jpg" }
```

Success (HTTP 200):
```json
{ "name": "Asha Verma", "bio": "Engineering student.", "image_url": "https://example.com/photo.jpg" }
```

Error (HTTP 400):
```json
{ "error": "Image URL must be a valid link starting with https://", "field": "image_url" }
```

Rules: name required (max 100 chars); bio required (max 300 chars); image URL required and must start with `https://`; malformed JSON or wrong types return 400.

## Screenshots
| Valid submission | Invalid submission |
|---|---|
| ![Valid](screenshots/valid-submission.png) | ![Invalid](screenshots/invalid-submission.png) |

To retake them yourself:
1. `screenshots/valid-submission.png` — enter a name, a bio (try `<b>hi</b>`), and a real `https://` image link, click **Generate Profile**, then capture the browser window (`Win+Shift+S`).
2. `screenshots/invalid-submission.png` — enter an image URL starting with `http://`, click **Generate Profile**, then capture the red error message.

## Upload to GitHub
Create an empty public repository on github.com, then in the VS Code terminal:
```
git init
git add .
git commit -m "User Profile Card Generator"
git branch -M main
git remote add origin https://github.com/<your-username>/user-profile-card-generator.git
git push -u origin main
```
