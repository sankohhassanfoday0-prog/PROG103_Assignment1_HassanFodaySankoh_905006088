# =====================================================
#  SMALL BUSINESS SALES CALCULATOR (SBSC)
#  Module  : PROG103 - Principles of Structured Programming
#  Student : Hassan [Your Last Name] | ID: [Your ID]
#  Uni     : Limkokwing University - Sierra Leone
# =====================================================


# ── CONSTANTS (never change during the program) ───────
BUSINESS_NAME = "Hassan's Store"
CURRENCY      = "SLL"
TAX_RATE      = 0.15      # 15% GST
DISCOUNT_RATE = 0.10      # 10% discount for large orders
DISCOUNT_MIN  = 500000    # Minimum amount to get discount


# ── DATA STORE ────────────────────────────────────────
sales = []    # List that holds all sale records


# =====================================================
# FUNCTION 1: calculate_total()
# Purpose   : Calculates discount, tax, and final total
# Parameters: quantity (int), price (float)
# Returns   : tuple of (subtotal, discount, tax, total)
# =====================================================
def calculate_total(quantity, price):
    subtotal = quantity * price          # Step 1: subtotal

    if subtotal >= DISCOUNT_MIN:         # Step 2: discount
        discount = subtotal * DISCOUNT_RATE
    else:
        discount = 0.0

    after_discount = subtotal - discount
    tax   = after_discount * TAX_RATE   # Step 3: tax
    total = after_discount + tax        # Step 4: final total

    return round(subtotal, 2), round(discount, 2), round(tax, 2), round(total, 2)


# =====================================================
# FUNCTION 2: add_sale()
# Purpose   : Collects sale input, calls calculate_total,
#             prints receipt, and saves record
# =====================================================
def add_sale():
    print("\n" + "=" * 50)
    print("          RECORD NEW SALE")
    print("=" * 50)

    # -- Input: Product name
    product = input("  Product Name  : ").strip()
    if product == "":
        print("  [!] Product name cannot be empty.")
        return

    # -- Input: Quantity (must be a whole number above 0)
    while True:
        try:
            quantity = int(input("  Quantity      : "))
            if quantity > 0:
                break
            else:
                print("  [!] Quantity must be above 0.")
        except ValueError:
            print("  [!] Enter a whole number.")

    # -- Input: Unit price (must be a number above 0)
    while True:
        try:
            price = float(input(f"  Unit Price ({CURRENCY}): "))
            if price > 0:
                break
            else:
                print("  [!] Price must be above 0.")
        except ValueError:
            print("  [!] Enter a valid number.")

    # -- Processing: call calculate_total function
    subtotal, discount, tax, total = calculate_total(quantity, price)

    # -- Determine sale category based on total
    if total >= 1000000:
        category = "Premium Sale"
    elif total >= 500000:
        category = "Large Sale"
    elif total >= 100000:
        category = "Medium Sale"
    else:
        category = "Small Sale"

    # -- Save record as a dictionary
    sale = {
        "id"       : len(sales) + 1,
        "product"  : product,
        "quantity" : quantity,
        "price"    : price,
        "subtotal" : subtotal,
        "discount" : discount,
        "tax"      : tax,
        "total"    : total,
        "category" : category
    }
    sales.append(sale)

    # -- Output: Print formatted receipt
    print()
    print("  " + "=" * 40)
    print(f"  {'RECEIPT':^40}")
    print(f"  {BUSINESS_NAME:^40}")
    print("  " + "=" * 40)
    print(f"  Product    : {product}")
    print(f"  Quantity   : {quantity}")
    print(f"  Unit Price : {CURRENCY} {price:,.2f}")
    print("  " + "-" * 40)
    print(f"  Subtotal   : {CURRENCY} {subtotal:,.2f}")
    print(f"  Discount   : {CURRENCY} -{discount:,.2f}")
    print(f"  Tax (15%)  : {CURRENCY} +{tax:,.2f}")
    print("  " + "-" * 40)
    print(f"  TOTAL      : {CURRENCY} {total:,.2f}")
    print(f"  Category   : {category}")
    print("  " + "=" * 40)
    print(f"  Sale #{sale['id']} saved successfully!")


# =====================================================
# FUNCTION 3: view_sales()
# Purpose   : Displays all recorded sales
# =====================================================
def view_sales():
    print("\n" + "=" * 50)
    print("            ALL SALES")
    print("=" * 50)

    if len(sales) == 0:
        print("  [!] No sales recorded yet.")
        return

    for s in sales:
        print(f"\n  Sale #{s['id']}  |  {s['category']}")
        print(f"  Product  : {s['product']}")
        print(f"  Quantity : {s['quantity']}")
        print(f"  Total    : {CURRENCY} {s['total']:,.2f}")
        print("  " + "-" * 30)

    grand_total = sum(s["total"] for s in sales)
    print(f"\n  Total Sales : {len(sales)}")
    print(f"  Grand Total : {CURRENCY} {grand_total:,.2f}")


# =====================================================
# FUNCTION 4: summary()
# Purpose   : Shows overall business performance report
# =====================================================
def summary():
    print("\n" + "=" * 50)
    print("        SALES SUMMARY REPORT")
    print("=" * 50)

    if len(sales) == 0:
        print("  [!] No sales data available.")
        return

    total_revenue  = 0.0
    total_tax      = 0.0
    total_discount = 0.0
    highest        = -1
    lowest         = float("inf")
    top_product    = ""

    for s in sales:
        total_revenue  += s["total"]
        total_tax      += s["tax"]
        total_discount += s["discount"]

        if s["total"] > highest:
            highest     = s["total"]
            top_product = s["product"]

        if s["total"] < lowest:
            lowest = s["total"]

    avg = round(total_revenue / len(sales), 2)

    print(f"\n  {'Transactions':<25}: {len(sales)}")
    print(f"  {'Gross Revenue':<25}: {CURRENCY} {round(total_revenue, 2):,.2f}")
    print(f"  {'Total Discounts':<25}: {CURRENCY} {round(total_discount, 2):,.2f}")
    print(f"  {'Total Tax Collected':<25}: {CURRENCY} {round(total_tax, 2):,.2f}")
    print(f"  {'Average Sale':<25}: {CURRENCY} {avg:,.2f}")
    print(f"  {'Highest Sale':<25}: {CURRENCY} {highest:,.2f}")
    print(f"  {'Lowest Sale':<25}: {CURRENCY} {lowest:,.2f}")
    print(f"  {'Best Product':<25}: {top_product}")
    print()


# =====================================================
# MAIN PROGRAM - controls the menu loop
# =====================================================
def main():
    print("\n" + "=" * 50)
    print(f"   Welcome to Small Business Sales Calculator")
    print(f"   {BUSINESS_NAME}  |  GST: 15%")
    print("=" * 50)

    running = True    # Boolean - controls the while loop

    while running:
        print("\n" + "=" * 50)
        print(f"   Transactions: {len(sales)}  |  "
              f"Revenue: {CURRENCY} {sum(s['total'] for s in sales):,.2f}")
        print("-" * 50)
        print("   [1]  Record New Sale")
        print("   [2]  View All Sales")
        print("   [3]  Sales Summary Report")
        print("   [0]  Exit")
        print("=" * 50)

        choice = input("   Enter choice (0-3): ").strip()

        if choice == "1":
            add_sale()
        elif choice == "2":
            view_sales()
        elif choice == "3":
            summary()
        elif choice == "0":
            print(f"\n  Final Revenue: {CURRENCY} {sum(s['total'] for s in sales):,.2f}")
            print("  Thank you. Ma'a salama!\n")
            running = False
        else:
            print("  [!] Invalid choice. Enter 0, 1, 2, or 3.")


# ── Entry point ───────────────────────────────────────
if __name__ == "__main__":
    main()