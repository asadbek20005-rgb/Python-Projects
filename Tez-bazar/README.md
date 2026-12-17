# Python Product Management

## Project Description

This project is a Python-based product management program. It processes a list of products and performs various operations, including filtering, sorting, calculating discounts, and analyzing product prices and stock levels.

## Author

- **Full Name:** Asadbek Shermatov
- **Group:** [26-101]

## How to Run

1. Clone this repository:
   ```bash
   git clone [https://github.com/asadbek20005-rgb/Python-Projects/tree/main/Tez-bazar]
   ```
2. Navigate to the project directory:
   ```bash
   cd [Tez-bazar]
   ```
3. Run the program:
   ```bash
   python main.py
   ```

## Topics Used

The project demonstrates the following Python concepts:

- **Lambda:** Creating anonymous functions.
- **Map:** Transforming product data.
- **Filter:** Selecting products based on specific conditions.
- **Sorted:** Sorting products by category and price.
- **Max and Min:** Finding the most and least expensive products.
- **List of Dictionaries:** Storing and processing product information.
- **Functions:** Organizing code into reusable functions.

## Program Output

```text
=== TezBozor report ===

1. By price: ['Bread', 'Milk', 'Sugar', 'Apple', 'Juice', 'Banana', 'Rice', 'Tea', 'Cheese', 'Honey']

2. Top 3 rated: ['Bread', 'Honey', 'Cheese']

3. In stock: ['Apple', 'Bread', 'Rice', 'Milk', 'Cheese', 'Tea', 'Honey', 'Juice']

4. Drinks: ['Tea', 'Juice']

5. 10% discount: [('Milk', 12600), ('Cheese', 85500)]

6. Most expensive: Honey | Cheapest: Bread

7. Stock value: 5931000 UZS

8. Labels: [('Apple', 'cheap'), ('Banana', 'cheap'), ('Bread', 'cheap'), ('Rice', 'expensive')]

9. Low stock: ['Cheese', 'Honey', 'Juice']

10. Category, then price: ['Bread', 'Milk', 'Cheese', 'Juice', 'Tea', 'Apple', 'Banana', 'Sugar', 'Rice', 'Honey']
```

## Project Structure

```text
tezbozor
│
├── data.py         
├── analytics.py     
├── main.py         
├── README.md
└── .gitignore       
```