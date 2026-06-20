# Simple Shopping App with Python and SQLite

## Project Description

This project is a simple shopping application developed in Python using SQLite as the database.

The application allows users to:

* Register a new account
* Login to the system
* View available products
* Purchase products through checkout
* Save orders in a SQLite database
* View previous orders
* Logout from the application

## Technologies Used

* Python 3
* SQLite Database
* Visual Studio Code
* Git & GitHub

## Database Structure

### Users Table

| Field    | Type    |
| -------- | ------- |
| id       | INTEGER |
| username | TEXT    |
| password | TEXT    |

### Orders Table

| Field    | Type    |
| -------- | ------- |
| id       | INTEGER |
| username | TEXT    |
| product  | TEXT    |
| price    | REAL    |

## Features

### Main Menu

* Login
* Register
* Exit

### Dashboard

* View Products
* Checkout
* View Orders
* Logout

## Sample Login

Username:
admin

Password:
1234

## How to Run

1. Open the project folder.
2. Run the application:

```bash
python app.py
```

3. Login or create a new account.
4. Start shopping.

## Author

Angjela Zefi
