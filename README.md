# BizTrack

## Application Description

BizTrack is a business management system designed for small woodworking and furniture restoration businesses. It allows users to manage customer information and orders through a web-based interface.

## Developer

Stephanie Brainard | Strayer University | CIS 375 Course Project

## Technologies Used

- Python 3.13
- SQLite
- Flask
- Streamlit
- Pandas
- Requests

## Application Features

- Add, search, edit, and delete customers
- Add, search, edit, and delete orders
- Automatic order total and balance calculations
- Input validation
- Error handling
- Web-based user interface

## Installation

Install Python 3.13

Install the required dependencies: 

```bash
pip install -r requirements.txt
```

## Running the Application

Open two separate terminals in the project directory.

### Start the Flask API

```bash
python -m app.routes.routes
```

### Start the Streamlit Interface

```bash
python -m streamlit run app/interface/streamlit_app.py
```

Open the following link in your browser:

http://localhost:8501

## Future Enhancements

- Authentication
- Inventory management
- Quote generation
- Invoice generation
- Reporting