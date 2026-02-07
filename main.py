
from ui import main_menu
from storage import initialize_data

if __name__ == "__main__":
    # Initialize system data
    initialize_data()
    
    # Start application
    main_menu()
