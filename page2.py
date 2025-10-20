from pyscript import document, display

def create_order(e):
    # Collect all checkbox elements
    items = [document.getElementById(f"item{i}") for i in range(1, 9)]

    # Compute total only for checked items
    total = sum(float(item.value) for item in items if item.checked)

    # Collect customer info
    customer_name = document.getElementById("customer").value
    customer_address = document.getElementById("address").value
    contact_number = document.getElementById("contact_number").value

    # Display outputs
    display(f"Order for: {customer_name}", target="order_output1")
    display(f"Address: {customer_address}", target="order_output2")
    display(f"Contact number: {contact_number}", target="order_output3")
    display(f"Total: ₱ {total:.2f}", target="show")
