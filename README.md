# Personal Finance Tracker

## Project Structure
- **Frontend**: Streamlit frontend application code
- **Backend**: FastAPI backend server code
- **Test**: Test cases for backend codes.
- **Requirements.txt**: List of required packages.
- **README.md**: Instruction to load and use application.

## Tech Stack

| Layer         | Technology                               |
| ------------- | ---------------------------------------- |
| Frontend      | Streamlit   		           |
| Backend       | FastAPI 				   |
| Database      | MySQL			           |
| ORM / Queries | Raw SQL with `mysql-connector-python`    |
| Testing       | `pytest`, `pydantic`			   |
| Mock Data     | `Faker`, custom Python scripts           |


## Folder Structure
```
personal_finance_tracker/
├── backend/
│   ├── db_helper.py
│   ├── server.py
│   ├── server.log
│   ├── logging_setup.py
│   ├── generate_mock_db.py
├── frontend/
│   ├── app.py
│   ├── analytics_cat_total_ui.py
│   ├── analytics_tren_ui.py
│   ├── view_add.py
│   ├── update_delete.py
├── test/
│   ├── backend/
│   |	├──test_db_helper.py
|   |  
│   └── conftest.py
└── requirements.txt
```


## Setup Instruction
1. **Clone the repository**:
```bash
    git clone 
    cd personal_finance_tracker
```
2. **Install dependencies**:
```commandline
    pip install -r requirements.txt
```
3. Start your MySQL server and generate mock expense data:

**Start MySQL server:**
- On macOS (Homebrew): `brew services start mysql`
- On Linux: `sudo service mysql start`
- On Windows: Start MySQL via Services or MySQL Workbench

**Then run:**
```commandline
    python backend/generate_mock_db.py
```
4. **Run the FastAPI server**:
```commandline
    uvicorn backend.server:app --reload
```
5. **Run Streamlit App**:
```commandline
    streamlit run frontend/app.py
```