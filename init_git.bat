@echo off
echo Initializing git repository...
git init
git add .
git commit -m "Initial commit: 5 Crowns card game implementation"
echo.
echo Git repository initialized successfully!
echo.
echo To connect to a remote repository (e.g., GitHub):
echo   git remote add origin <your-repo-url>
echo   git branch -M main
echo   git push -u origin main
