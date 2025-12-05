# CRUD en Python ;)

## Nombre: Felipe Pinzon Segura
## Marticula: 2530495
## Grupo: IM 1-2

# Resumen Ejecutivo
"""
- CRUD significa Crear, Leer, Actualizar y Eliminar: las cuatro operaciones
  básicas para el almacenamiento persistente. Crear añade nuevos elementos,
  Leer recupera elementos, Actualizar modifica elementos existentes y 
  Eliminar elimina elementos.
- Elegí una estructura de diccionario (dict) porque proporciona una 
  complejidad de tiempo O(1) para las búsquedas por ID, lo que es 
  eficiente para las operaciones CRUD.
- El uso de funciones organiza el código en unidades lógicas, haciéndolo
  más legible, mantenible y testeable.
- Mi programa incluye: menú principal, operación de creación, operación de
  lectura, operación de actualización, operación de eliminación y 
  funcionalidad de listar todos los elementos.
"""

# Problem : Gestor CRUD usando diccionarios y/o listas con funciones.
"""
Description: Program that implements a simple CRUD (Create, Read,
Update, Delete) for items stored in a dictionary, using separate
functions for each operation and a text menu for user interaction.

Inputs:
- User menu options (integer)
- For CREATE/UPDATE: item_id, name, price, quantity
- For READ/DELETE: item_id

Outputs:
- Messages indicating the result of each operation:
  "Item created", "Item updated", "Item deleted", "Item not found",
  "Items list:", etc.

Validations:
- Menu option must be valid (0-5)
- item_id must not be empty after stripping whitespace
- Numeric fields must be valid numbers and greater than or equal to 0
- Creating an item with an existing ID is not allowed
- For READ/UPDATE/DELETE, if ID doesn't exist, show "Item not found"

Test cases:
1) Normal: Create item (id: "001", name: "Apple", price: 1.5, quantity: 10),
   read it, update quantity to 15, then delete it.
2) Border: Create item with minimal valid data (price: 0.0, quantity: 0)
   and with maximum length ID.
3) Error: Invalid menu option (e.g., 99), empty ID, non-numeric price.
"""

import sys

# Constantes
EXIT_OPTION = 0
CREATE_OPTION = 1
READ_OPTION = 2
UPDATE_OPTION = 3
DELETE_OPTION = 4
LIST_OPTION = 5
MAX_NAME_LENGTH = 100


def display_menu():
    """Display the main menu options."""
    print("\n=== CRUD Inventory Manager ===")
    print(f"{CREATE_OPTION}. Create item")
    print(f"{READ_OPTION}. Read item by ID")
    print(f"{UPDATE_OPTION}. Update item by ID")
    print(f"{DELETE_OPTION}. Delete item by ID")
    print(f"{LIST_OPTION}. List all items")
    print(f"{EXIT_OPTION}. Exit")
    print("=" * 30)


def get_valid_input(prompt, input_type=str, min_value=None, max_value=None):
    """
    Get and validate user input.
    
    Args:
        prompt: Message to display to user
        input_type: Expected type (str, int, float)
        min_value: Minimum acceptable value (for numbers)
        max_value: Maximum acceptable value (for numbers)
    
    Returns:
        Validated input of specified type or None if invalid
    """
    try:
        user_input = input(prompt).strip()
        
        if not user_input and input_type != str:
            return None
            
        if input_type == int:
            value = int(user_input)
            if min_value is not None and value < min_value:
                print(f"Error: Value must be at least {min_value}")
                return None
            if max_value is not None and value > max_value:
                print(f"Error: Value must be at most {max_value}")
                return None
            return value
            
        elif input_type == float:
            value = float(user_input)
            if min_value is not None and value < min_value:
                print(f"Error: Value must be at least {min_value}")
                return None
            if max_value is not None and value > max_value:
                print(f"Error: Value must be at most {max_value}")
                return None
            return value
            
        else:  # string
            if not user_input:
                print("Error: Input cannot be empty")
                return None
            if max_value is not None and len(user_input) > max_value:
                print(f"Error: Input too long (max {max_value} characters)")
                return None
            return user_input
            
    except ValueError:
        print(f"Error: Invalid input. Expected {input_type.__name__}")
        return None
    except Exception as e:
        print(f"Error: {str(e)}")
        return None


def create_item(inventory, item_id, name, price, quantity):
    """
    Create a new item in the inventory.
    
    Args:
        inventory: Dictionary containing all items
        item_id: Unique identifier for the item
        name: Item name
        price: Item price (float)
        quantity: Item quantity (int)
    
    Returns:
        True if item was created, False otherwise
    """
    if item_id in inventory:
        print(f"Error: Item with ID '{item_id}' already exists")
        return False
    
    inventory[item_id] = {
        "name": name,
        "price": price,
        "quantity": quantity
    }
    print(f"Item '{item_id}' created successfully")
    return True


def read_item(inventory, item_id):
    """
    Read an item from the inventory by ID.
    
    Args:
        inventory: Dictionary containing all items
        item_id: ID of item to read
    
    Returns:
        Item dictionary if found, None otherwise
    """
    if item_id not in inventory:
        print(f"Item '{item_id}' not found")
        return None
    
    item = inventory[item_id]
    print(f"\nItem ID: {item_id}")
    print(f"Name: {item['name']}")
    print(f"Price: ${item['price']:.2f}")
    print(f"Quantity: {item['quantity']}")
    return item


def update_item(inventory, item_id, new_name, new_price, new_quantity):
    """
    Update an existing item in the inventory.
    
    Args:
        inventory: Dictionary containing all items
        item_id: ID of item to update
        new_name: New name for the item
        new_price: New price for the item
        new_quantity: New quantity for the item
    
    Returns:
        True if item was updated, False otherwise
    """
    if item_id not in inventory:
        print(f"Item '{item_id}' not found")
        return False
    
    inventory[item_id] = {
        "name": new_name,
        "price": new_price,
        "quantity": new_quantity
    }
    print(f"Item '{item_id}' updated successfully")
    return True


def delete_item(inventory, item_id):
    """
    Delete an item from the inventory.
    
    Args:
        inventory: Dictionary containing all items
        item_id: ID of item to delete
    
    Returns:
        True if item was deleted, False otherwise
    """
    if item_id not in inventory:
        print(f"Item '{item_id}' not found")
        return False
    
    del inventory[item_id]
    print(f"Item '{item_id}' deleted successfully")
    return True


def list_items(inventory):
    """
    List all items in the inventory.
    
    Args:
        inventory: Dictionary containing all items
    
    Returns:
        Number of items listed
    """
    if not inventory:
        print("Inventory is empty")
        return 0
    
    print("\n=== All Items ===")
    print(f"{'ID':<10} {'Name':<20} {'Price':<10} {'Quantity':<10}")
    print("-" * 50)
    
    for item_id, item in inventory.items():
        print(f"{item_id:<10} {item['name']:<20} ${item['price']:<9.2f} {item['quantity']:<10}")
    
    print(f"\nTotal items: {len(inventory)}")
    return len(inventory)


def main():
    """Main function to run the CRUD inventory manager."""
    # Inicializar inventario como diccionario vacío
    # Estructura: {item_id: {"name": str, "price": float, "quantity": int}}
    inventory = {}
    
    print("Welcome to the Inventory CRUD Manager!")
    
    while True:
        display_menu()
        
        option = get_valid_input("Enter your choice (0-5): ", int, 0, 5)
        if option is None:
            continue
        
        if option == EXIT_OPTION:
            print("Thank you for using the Inventory Manager. Goodbye!")
            break
        
        elif option == CREATE_OPTION:
            print("\n--- Create New Item ---")
            item_id = get_valid_input("Enter item ID: ", str)
            if item_id is None:
                continue
                
            name = get_valid_input("Enter item name: ", str, max_value=MAX_NAME_LENGTH)
            if name is None:
                continue
                
            price = get_valid_input("Enter item price: ", float, 0.0)
            if price is None:
                continue
                
            quantity = get_valid_input("Enter item quantity: ", int, 0)
            if quantity is None:
                continue
            
            create_item(inventory, item_id, name, price, quantity)
        
        elif option == READ_OPTION:
            print("\n--- Read Item ---")
            item_id = get_valid_input("Enter item ID to read: ", str)
            if item_id is None:
                continue
            read_item(inventory, item_id)
        
        elif option == UPDATE_OPTION:
            print("\n--- Update Item ---")
            item_id = get_valid_input("Enter item ID to update: ", str)
            if item_id is None:
                continue
            
            # Check if item exists first
            if item_id not in inventory:
                print(f"Item '{item_id}' not found")
                continue
            
            print(f"Current values for '{item_id}':")
            read_item(inventory, item_id)
            print("\nEnter new values:")
            
            name = get_valid_input(f"Enter new name (current: {inventory[item_id]['name']}): ", 
                                  str, max_value=MAX_NAME_LENGTH)
            if name is None:
                continue
                
            price = get_valid_input(f"Enter new price (current: {inventory[item_id]['price']}): ", 
                                   float, 0.0)
            if price is None:
                continue
                
            quantity = get_valid_input(f"Enter new quantity (current: {inventory[item_id]['quantity']}): ", 
                                      int, 0)
            if quantity is None:
                continue
            
            update_item(inventory, item_id, name, price, quantity)
        
        elif option == DELETE_OPTION:
            print("\n--- Delete Item ---")
            item_id = get_valid_input("Enter item ID to delete: ", str)
            if item_id is None:
                continue
            delete_item(inventory, item_id)
        
        elif option == LIST_OPTION:
            print("\n--- List All Items ---")
            list_items(inventory)
        
        else:
            print("Error: Invalid option. Please try again.")
    
    return 0


def run_test_cases():
    """Run the predefined test cases."""
    print("\n" + "="*50)
    print("RUNNING TEST CASES")
    print("="*50)
    
    test_inventory = {}

if __name__ == "__main__":
    # Descomente la siguiente línea para ejecutar casos de prueba en lugar del modo interactivo
    # run_test_cases()  
    
    # Ejecutar el programa interactivo principal
    sys.exit(main())

# CONCLUSIONES
"""
- Using functions significantly simplified the CRUD implementation by
  separating concerns, making code more modular and easier to debug.
- The dictionary structure provided efficient O(1) lookups by ID, which
  is crucial for CRUD operations where items are frequently accessed.
- Input validation was challenging but using a generic validation function
  helped reduce code duplication and ensure consistency.
- This CRUD could be extended to use file persistence (JSON/CSV) or
  database integration while keeping the same function interfaces,
  demonstrating good separation of concerns.
"""

# REFERENCIAS
"""
1) Python - Data Structures:
   URL: https://docs.python.org/3/tutorial/datastructures.html
2) Python - More Control Flow Tools:
   URL: https://docs.python.org/3/tutorial/controlflow.html#defining-functions
3) Real Python - Dictionaries In Python:
   URL: https://realpython.com/python-dicts/
4) Real Python - Object-Oriented Programming in Python:
   URL: https://www.geeksforgeeks.org/crud-operations-in-python/
"""

# REPOSITORIO DE GITHUB
"""
    URL: https://github.com/FelipePinzonS/CRUD_En_Python.git
"""