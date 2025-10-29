--->Task 1: Get Matching Person Names
--->Objective



Build a name-matching system that finds the most similar names from a dataset when a user inputs a name.

--->Project Description



This project implements a Vector Database Search–based name matching system using Sentence Transformers and FAISS.
It compares an input name with a predefined dataset of names and finds the most similar matches ranked by their similarity scores.

--->Project Structure
NameMatchingSystem/
│
├── main.py               # Main Python script (core logic)
├── requirements.txt      # Dependencies file
├── README.md             # Documentation
└── data/
    └── names_dataset.py  # List of names (dataset)

--->Setup Instructions
Step 1: Clone or Download the Project
git clone https://github.com/<your-username>/NameMatchingSystem.git
cd NameMatchingSystem

Step 2: Create Virtual Environment (optional but recommended)
python -m venv venv
venv\Scripts\activate      # For Windows
source venv/bin/activate   # For Linux/Mac

Step 3: Install Dependencies
pip install -r requirements.txt

--->How to Run the Project



Run the main Python script:

python main.py




When prompted, enter a name to find the most similar names.

--->Example Input & Output
Input:
Enter a name to find similar names: Geeta

Output:
Encoding name dataset...
Vector database created successfully!

Best Match:
Geetha (Similarity Score: 0.96)

Top 5 Similar Names:
1. Geetha — Score: 0.96
2. Gita — Score: 0.94
3. Gitu — Score: 0.91
4. Gayathri — Score: 0.72
5. Seetha — Score: 0.67

--->Dependencies
Library	Purpose
sentence-transformers	Generates vector embeddings for each name
faiss-cpu	Efficient similarity search using cosine similarity
numpy	Handles vector and numerical operations

