print("START")

import mysql.connector



# -------------------- DATABASE CONNECTION --------------------
def get_connection():
    conn = mysql.connector.connect(
        host="127.0.0.1",
        user="inventory_app",
        password="inv123",
        database="inventory_db",
        auth_plugin="mysql_native_password",
        use_pure=True,
        connection_timeout=5
    )
    return conn


# -------------------- AVAILABILITY CHECK --------------------
def check_availability(conn, product_code):
    cursor = conn.cursor(buffered=True)

    query = """
    SELECT current_stock_quantity, product_code
    FROM inventory_showers
    WHERE product_code = %s
    """

    cursor.execute(query, (product_code,))
    result = cursor.fetchone()

    if result:
        stock, code = result
        stock = int(stock)

        print("\nProduct Code:", code)
        print("Available Stock:", stock)

        if stock > 0:
            print("Status: In Stock")
        else:
            print("Status: Out Of Stock")
    else:
        print("\nProduct not found")

    cursor.close()


# -------------------- SOLD QUANTITY --------------------
def sold_quantity(conn, product_code):
    cursor = conn.cursor(buffered=True)

    query = """
    SELECT quantity_received, current_stock_quantity
    FROM inventory_showers
    WHERE product_code = %s
    """

    cursor.execute(query, (product_code,))
    result = cursor.fetchone()
    cursor.close()

    if result:
        received, stock = result
        received = int(received)
        stock = int(stock)
        sold = received - stock
        return received, stock, sold
    else:
        return None


# -------------------- CATEGORY SUMMARY --------------------
def category_summary(conn):
    cursor = conn.cursor(buffered=True)

    query = """
    SELECT 
        shower_category,
        SUM(quantity_received) AS total_received,
        SUM(current_stock_quantity) AS total_stock,
        SUM(quantity_received) - SUM(current_stock_quantity) AS total_sold
    FROM inventory_showers
    GROUP BY shower_category
    """

    cursor.execute(query)
    results = cursor.fetchall()
    cursor.close()

    return results


# -------------------- DEMAND DATA --------------------
def demand_data(conn):
    cursor = conn.cursor(buffered=True)

    query = """
    SELECT 
        shower_category,
        SUM(quantity_received) AS total_received,
        SUM(current_stock_quantity) AS total_stock,
        SUM(quantity_received) - SUM(current_stock_quantity) AS total_sold
    FROM inventory_showers
    GROUP BY shower_category
    """

    cursor.execute(query)
    results = cursor.fetchall()
    cursor.close()

    demand_results = []

    for category, total_received, total_stock, total_sold in results:
        total_received = int(total_received)
        total_sold = int(total_sold)

        if total_received > 0:
            sold_percentage = (total_sold / total_received) * 100
        else:
            sold_percentage = 0

        if sold_percentage >= 70:
            demand_label = "High Demand"
        elif sold_percentage >= 30:
            demand_label = "Average Demand"
        else:
            demand_label = "Low Demand"

        demand_results.append(
            (category, total_received, total_sold, round(sold_percentage, 2), demand_label)
        )

    return demand_results


# -------------------- MAIN FUNCTION --------------------
def main():
    conn = get_connection()

    product_code = input("Enter product code: ").strip()

    # Availability
    check_availability(conn, product_code)

    # Sold quantity
    sold_result = sold_quantity(conn, product_code)
    if sold_result:
        received, stock, sold = sold_result
        print("\nQuantity Received:", received)
        print("Quantity Sold:", sold)

    # Category summary
    print("\nCategory Summary:")
    for row in category_summary(conn):
        print(row)

    # Demand analysis
    print("\nDemand Analysis:")
    for row in demand_data(conn):
        print(row)

    conn.close()


# -------------------- ENTRY POINT --------------------
if __name__ == "__main__":
    main()



        











