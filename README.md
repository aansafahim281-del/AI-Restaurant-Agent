# 🍽️ AI Restaurant Agent

## Project Overview

AI Restaurant Agent is an intelligent restaurant assistant built using Python, Streamlit, Pydantic AI, and Google Gemini.

It helps customers ask restaurant-related questions, place food orders, book tables, cancel orders and reservations, and submit complaints.

## Features

- **AI Chatbot:** Answers restaurant-related questions using the restaurant knowledge base.
- **Food Ordering:** Customers can select food items, quantity, and delivery area and view the total bill.
- **Table Reservation:** Customers can book tables according to date, time, and party size.
- **Order Cancellation:** Allows order cancellation according to the restaurant's cancellation policy.
- **Reservation Cancellation:** Allows cancellation at least 2 hours before the reservation.
- **Complaint Management:** Verifies Order IDs and records customer complaints within 24 hours.
- **CSV Storage:** Saves orders, reservations, and complaints.
- **Input Validation:** Validates email addresses, quantities, dates, and booking times.

## Technologies Used

- Python
- Streamlit
- Pydantic AI
- Google Gemini
- CSV
- Python-dotenv

## Project Structure

```text
AI Restaurant Agent/
│
├── app.py
├── restaurant_kb.txt
├── requirements.txt
├── .gitignore
├── README.md
├── TEST_CASES.md
│
└── Screenshots/
```

*Note: The `.env` file and customer CSV data files are not included in GitHub for security and privacy.*

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/aansafahim281-del/AI-Restaurant-Agent.git
```

### 2. Open the Project Folder

```bash
cd "AI-Restaurant-Agent"
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

Windows PowerShell:

```bash
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure API Key

Create a `.env` file in the project folder and add your Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Replace the example value with your actual Gemini API key.

### 7. Run the Application

```bash
streamlit run app.py
```

The application will open in your web browser.

## Data Storage

The application uses CSV files to store information:

- `orders.csv` — Stores customer food orders.
- `reservations.csv` — Stores table reservations.
- `complaints.csv` — Stores customer complaints.

These files are generated locally when
