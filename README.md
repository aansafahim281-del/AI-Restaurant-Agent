# 🍽️ AI Restaurant Agent

## Project Overview
AI Restaurant Agent is an intelligent restaurant assistant built using Python, Streamlit, Pydantic AI and Google Gemini.

It helps customers ask restaurant-related questions, place food orders, book tables and submit complaints.

## Features

- **AI Chatbot:** Answers restaurant-related questions using the restaurant knowledge base.
- **Food Ordering:** Customers can select food, quantity and delivery area and view the total bill.
- **Table Reservation:** Customers can book tables according to date, time and party size.
- **Order Cancellation:** Allows cancellation within 5 minutes.
- **Reservation Cancellation:** Allows cancellation at least 2 hours before the reservation.
- **Complaint Management:** Verifies Order IDs and records complaints within 24 hours.
- **CSV Storage:** Saves orders, reservations and complaints.
- **Input Validation:** Validates email addresses, quantities, dates and booking times.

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
├── .env
├── .gitignore
├── README.md
│
├── orders.csv
├── reservations.csv
└── complaints.csv
```

## Installation

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_LINK
```

### 2. Open the Project Folder

```bash
cd "AI Restaurant Agent"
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

Create a `.env` file in the project folder:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Replace the example value with your actual Gemini API key.

### 7. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## Data Storage

The application uses CSV files:

- `orders.csv` — Stores customer food orders.
- `reservations.csv` — Stores table reservations.
- `complaints.csv` — Stores customer complaints.

## AI Architecture

```text
Customer
   |
   v
Streamlit User Interface
   |
   +----------------------+
   |                      |
   v                      v
Restaurant Forms      Pydantic AI Agent
   |                      |
   v                      v
CSV Files             Google Gemini
                          |
                          v
                  Restaurant Knowledge Base
                          |
                          v
                    Chatbot Response
```

## Security

- API keys are stored in environment variables.
- Customer records are stored locally in CSV files.
- The chatbot is instructed not to disclose other customers' information.
- Only restaurant-related questions are supported.

## Author

**Aansa Fahim**

## Project Purpose

This project was developed as a Generative AI assignment to demonstrate an AI-powered restaurant assistant with conversational question answering and automated restaurant operations.