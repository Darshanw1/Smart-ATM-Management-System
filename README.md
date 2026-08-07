# Smart ATM Management System

A Python-based Smart ATM Management System that uses MongoDB to store customer account information securely. The application allows users to create accounts, log in, check balances, deposit money, withdraw money, change their PIN, and view transaction history through a command-line interface.


## Features

- Create New Account
- Secure Login using PIN
- Check Account Balance
- Deposit Money
- Withdraw Money
- Change PIN
- View Transaction History
- Logout
- MongoDB Database Integration


## Technologies Used

- Python 3
- MongoDB
- PyMongo
- VS Code
- Git
- GitHub


## Project Structure

```
Smart-ATM-Management-System/
│
├── app.py
├── database.py
├── config.py
├── requirements.txt
├── README.md
├── .gitignore
└── screenshots/
```


## Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/Smart-ATM-Management-System.git
```

Go to the project folder:

```bash
cd Smart-ATM-Management-System
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment:

### Windows

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the project:

```bash
python app.py
```
## MongoDB Database

The application stores account information in MongoDB.

Each account document contains:

```json
{
  "name": "Darshan",
  "account_number": "1234567890",
  "pin": "1234",
  "balance": 5000,
  "transactions": []
}
```

## Future Improvements

- Encrypt PIN using bcrypt
- Add transaction timestamps
- Improve user interface
- Add money transfer between accounts
- Add account deletion feature


## Author

**Darshan Wadhe**

Computer Science Engineering (AI & ML)

GitHub: https://github.com/yourusername