# 🎓 EduPredict – Student Academic Performance Prediction System

## 📌 Project Overview
EduPredict is an interactive Student Academic Performance Prediction System developed using Python and Streamlit.

The system provides an interactive dashboard where users can enter student academic information and generate simulated predictions of academic performance. It also includes user authentication, SQLite database integration, prediction history, and interactive data visualizations.

This project is developed as part of Assignment 2. The current version focuses on demonstrating the dashboard interface and its basic functionality. Predictions are simulated; a trained Machine Learning model is not included at this stage.

## 🎯 Project Objectives
The main objectives of EduPredict are to:

- Analyze student academic performance.
- Explore factors related to students' academic results.
- Develop an interactive dashboard for student performance analysis.
- Generate simulated academic performance predictions.
- Store user accounts and prediction history in a database.
- Implement secure user authentication using password hashing.
- Prepare the system for future Machine Learning development.

## 📊 Dataset
This project uses the **Student Performance Dataset** from the UCI Machine Learning Repository.

**Dataset Source:** UCI Machine Learning Repository  
**Dataset URL:** https://archive.ics.uci.edu/dataset/320/student+performance

### Dataset Details

- Original dataset file: `student-mat.csv`
- Project dataset file: `student_performance.csv`
- Number of student records: 395
- Number of attributes: 33
- Target variable: `G3` (Final Grade)
- Dataset type: Student academic performance data

The dataset is stored in the following location:

```text
data/student_performance.csv
```

### Important Dataset Features
- `school`: Student's school
- `sex`: Student's sex
- `age`: Student's age
- `studytime`: Weekly study-time category
- `absences`: Number of school absences
- `G1`: First-period grade
- `G2`: Second-period grade
- `G3`: Final grade (target variable)

### Future Dataset Usage
The dataset will support future project development, including:

- Data preprocessing
- Exploratory Data Analysis (EDA)
- Feature analysis and selection
- Machine Learning model training
- Model evaluation
- Real student performance prediction

**Note:** The current dashboard uses simulated predictions to demonstrate application functionality. The dataset is included for future Machine Learning development.

## 🛠️ Technologies Used
- **Python:** Main programming language
- **Streamlit:** Interactive web application development
- **Pandas:** Data handling and analysis
- **NumPy:** Numerical operations
- **Matplotlib:** Data visualization
- **Seaborn:** Statistical visualization
- **Plotly:** Interactive charts
- **Scikit-learn:** Future Machine Learning development
- **SQLite:** Database management
- **Bcrypt:** Password hashing and verification

## 📁 Project Structure
```text
Student_Performance_ML/
│
├── app.py
├── auth.py
├── database.py
├── dashboard.py
│
├── pages/
│   ├── home.py
│   ├── prediction.py
│   └── about.py
│
├── data/
│   └── student_performance.csv
│
├── requirements.txt
├── README.md
├── .gitignore
└── myvenv/
```

**Note:** The virtual environment folder (`myvenv/`) and database files are excluded from GitHub. Include `assets/` in this structure only if that folder actually exists in your project.

## 🔐 User Authentication
EduPredict provides separate Sign Up and Login functionality.

### Sign Up
New users can create an account by providing:

- Username
- Email address
- Password
The system validates user input before registering a new account.

Passwords are hashed using the `bcrypt` library before being stored in the database.

### Login
Registered users can log in using their email address and password.

The system verifies login credentials against the stored database records. Only authenticated users can access protected application pages.

## 🗄️ Database Integration
EduPredict uses SQLite for database management.

The database contains two main tables:

### 1. Users Table
Stores registered user information, including:

- User ID
- Username
- Email
- Hashed password

### 2. Predictions Table
Stores prediction records associated with the logged-in user, including:

- Student name
- Study hours
- Attendance percentage
- Previous marks
- Assignment completion
- Predicted marks
- Performance category
- Prediction date
Each user's prediction history is stored and retrieved according to their account.

The database file (`users.db`) is excluded from GitHub using `.gitignore`.

## 📊 Dashboard
The dashboard provides an overview of student prediction records through statistics and interactive visualizations.

### Dashboard Features
- Total Students
- Average Marks
- Pass Rate
- Total Predictions
- Student Performance Chart
- Performance Distribution Chart
- Student Prediction Records

Dashboard information is generated using prediction records stored in the SQLite database.

## 🤖 Prediction System
The Prediction page allows users to enter the following student information:

- Student Name
- Weekly Study Hours
- Attendance Percentage
- Previous Marks
- Assignment Completion

After clicking the **Predict Performance** button, the system calculates estimated marks using a predefined formula and assigns a performance category.

### Performance Categories
- Excellent
- Good
- Needs Improvement

The prediction results are saved in the database and can be viewed in the prediction history.

**Important:** The current prediction system uses a simulated calculation and does not use a trained Machine Learning model.

## 🏠 Application Pages
### 1. Home
Provides an introduction to EduPredict and explains the project's main features and objectives.

### 2. Prediction
Allows users to enter student information, generate simulated predictions, and view prediction history.

### 3. About
Provides information about the project, its purpose, objectives, and technologies.

### 4. Dashboard
Displays student performance statistics, interactive charts, and stored prediction records.

## ⚙️ Installation and Setup
Follow these steps to run EduPredict on your computer.

### 1. Download or Clone the Repository
Download the project from GitHub or clone it using:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Open the project folder in VS Code.

### 2. Create a Virtual Environment
```bash
python -m venv myvenv
```

### 3. Activate the Virtual Environment
For Windows PowerShell:

```powershell
.\myvenv\Scripts\Activate.ps1
```

### 4. Install Dependencies
```bash
python -m pip install -r requirements.txt
```

## ▶️ Running the Application
After installing the required packages, run:

```bash
streamlit run app.py
```

The application will start in your browser.

## 🔒 Security and File Management
The project uses password hashing and input validation to improve account security.

The following files and folders are excluded from GitHub:

```text
myvenv/
.venv/
venv/
users.db
.env
__pycache__/
*.pyc
```

Database files, virtual environments, and sensitive information should not be uploaded to the public repository.

## 🚀 Future Enhancements
Future development will focus on:

1. Data cleaning and preprocessing
2. Exploratory Data Analysis (EDA)
3. Feature selection
4. Machine Learning model training
5. Model evaluation and performance measurement
6. Comparison of different Machine Learning algorithms
7. Integration of real model-based predictions
8. Improved dashboard analytics and visualizations

## 👩‍💻 Project Information
- **Project Name:** EduPredict
- **Project Title:** Student Academic Performance Prediction System
- **Programming Language:** Python
- **Framework:** Streamlit
- **Database:** SQLite
- **Dataset:** UCI Student Performance Dataset (Mathematics)
- **Project Stage:** Initial Interactive Dashboard – Assignment 2
- **Prediction Type:** Simulated Predictions