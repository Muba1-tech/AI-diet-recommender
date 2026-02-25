🥗 AI Diet Recommender (GUI Project)
A simple AI-based Diet Recommendation System built using Python, Pandas, and Tkinter GUI.
This project takes user health details and suggests a diet plan based on calories and goal (weight loss, gain, or maintenance).
Fully offline.
No internet required.
Beginner-friendly structure.
📌 Features
GUI Application (Tkinter)
Large CSV dataset support
Calorie calculation logic
Diet recommendation based on:
Age
Height
Weight
Activity Level
Goal (Weight Loss / Gain / Maintain)
Simple charts (matplotlib)
Offline working (no APIs)
📂 Project Structure
Copy code

Diet-Recommender/
│
├── app/
│   └── gui.py
│
├── src/
│   ├── recommender.py
│   ├── calculator.py
│   └── data_loader.py
│
├── data/
│   └── nutrition_dataset.csv
│
├── outputs/
│   └── (generated charts saved here)
│
├── main.py
├── requirements.txt
└── README.md
🧾 Dataset Format (VERY IMPORTANT)
Your CSV file must be inside the data folder and named:
Copy code

nutrition_dataset.csv
Required Columns:
Copy code

food,calories,protein,carbs,fat,meal_type
Example row:
Copy code

Oats,389,16.9,66.3,6.9,Breakfast
If column name food is missing, the app will show error.
🛠️ Requirements
Install these libraries:
pandas
matplotlib
tkinter (comes with Python)
numpy
📦 Installation (Step-by-Step)
Step 1: Open Command Prompt
Go to your project folder:
Copy code

cd Desktop\Diet-Recommender
Step 2: Create Virtual Environment
Copy code

python -m venv env
Step 3: Activate Environment (Windows)
Copy code

env\Scripts\activate
You should see:
Copy code

(env) C:\YourFolder>
Step 4: Install Dependencies
Copy code

pip install pandas matplotlib numpy
OR if using requirements file:
Copy code

pip install -r requirements.txt
▶️ How To Run The Project (GUI)
After activating environment, run:
Copy code

python main.py
This will open the GUI window directly.
No Streamlit.
No Flask.
Only desktop GUI.
🧪 How To Use The App
Enter Age
Enter Weight (kg)
Enter Height (cm)
Select Activity Level
Select Goal:
Weight Loss
Weight Gain
Maintain
Click Generate Diet Plan
Output will show:
Daily calorie needs
Recommended foods
Meal suggestions
Chart (saved in outputs folder)
📊 Output Folder
All generated charts and results are saved automatically in:
Copy code

outputs/
❗ Common Errors & Fixes
Error: "Missing required column: food"
Fix:
Ensure CSV has column named exactly: food
No capital letters like Food or FOOD
Correct:
Copy code

food,calories,protein,carbs,fat,meal_type
Error: GUI opens and closes instantly
Run using:
Copy code

python main.py
pause
This will show the actual error in terminal.
Error: Module not found
Make sure environment is activated:
Copy code

env\Scripts\activate
Then install:
Copy code

pip install pandas matplotlib numpy
💻 Tech Stack
Python 3.10+
Pandas (Data Handling)
NumPy (Calculations)
Matplotlib (Charts)
Tkinter (GUI)
🎯 Project Type
Beginner to Intermediate AI Project
Fully Offline Software Project
Suitable for GitHub Portfolio
VS Code Compatible
Free & Open Source
🚀 Future Improvements (Optional)
Add BMI calculator
Add ML model for smarter recommendations
Add weekly diet planner
Add food filtering (veg/non-veg)
Export diet plan as PDF