# PixelGuide – Gamified Photoshop Learning Platform

A beginner-friendly Flask starter project with a responsive dark interface, Photoshop learning modules, module quizzes, tool-identification activities, XP, and a basic progress report.

## Requirements
- Python 3.9 or newer
- Internet connection for Google Fonts (the app still works without them)

## Setup (Windows)
1. Extract the ZIP file.
2. Open the extracted `pixelguide_gamified` folder in VS Code.
3. Open the VS Code terminal: **Terminal > New Terminal**.
4. Create a virtual environment (recommended):
   ```bash
   py -m venv venv
   venv\Scripts\activate
   ```
5. Install Flask:
   ```bash
   py -m pip install flask
   ```
6. Run the website:
   ```bash
   py app.py
   ```
7. Open the local address shown in the terminal, usually:
   `http://127.0.0.1:5000`

## Included activities
- Ten Photoshop learning modules with lesson explanations.
- 50-question quiz in every module (pass mark: 35).
- Five-scenario “Tool Detective” activity.
- Automatic answer checking and explanations.
- XP points, module completion, and level display.
- Basic progress report.

## Important demo notes
- Progress is stored in Flask's browser session, not in a permanent database.
- This is a single-learner prototype, not yet a multi-user classroom system.
- Teacher reports only show the current browser session.
- The quizzes support familiarity and formative practice. They do not by themselves prove Photoshop mastery.
- Before deployment, replace the Flask `secret_key` with a secure environment-based value, turn off debug mode, add authentication, and use a database such as SQLite or PostgreSQL.
- Use Adobe Photoshop screenshots/icons only when you have permission to use them. The sample interface uses original CSS artwork and text descriptions.

## Developers
- Allado, Khyzer Vonn Axzell
- Corpuz, Christian Roz
- Garcia, Nicoles
- Ramoz, Gherly Anne

## Adding your own screenshots
Put image files in `static/screenshots/` named `module1_toolbar.png`, `module2_lasso.png`, and so on. They appear automatically on the matching module page.
