from collections import deque

class CameraBookingSystem:
    def __init__(self):
        # 1. QUEUE: To manage booking requests (First-In-First-Out)
        self.booking_queue = deque()
        
        # 2. STACK: To manage undo operations (Last-In-First-Out)
        self.action_stack = []
        
        # 3. TREE: Hierarchical organization of equipment using nested dictionaries/lists
        self.equipment_tree = {
            "Equipment": {
                "Cameras": ["DSLR Camera", "Mirrorless Camera", "Cinema Camera"],
                "Lenses": ["50mm Prime", "70-200mm Zoom", "100mm Macro"],
                "Accessories": {
                    "Drones": ["DJI Mavic 3", "FPV Drone"],
                    "Lighting": ["Key Light", "Fill Light", "RGB Tube"]
                }
            }
        }
        
        # 4. GRAPH: Adjacency list representing connections between shooting locations
        self.location_graph = {
            "Main Studio": ["Editing Room", "Outdoor Set"],
            "Editing Room": ["Main Studio", "Sound Booth"],
            "Outdoor Set": ["Main Studio"],
            "Sound Booth": ["Editing Room"]
        }

    # --- QUEUE & STACK OPERATIONS ---
    
    def add_booking(self, client_name):
        """Adds a booking to the queue and records the action on the stack."""
        self.booking_queue.append(client_name)
        self.action_stack.append(('add', client_name))
        print(f"Success: Booking for '{client_name}' added to the queue.")

    def process_booking(self):
        """Processes the first booking in the queue (FIFO)."""
        if not self.booking_queue:
            print("Error: No bookings in the queue to process.")
            return
        
        client_name = self.booking_queue.popleft()
        self.action_stack.append(('process', client_name))
        print(f"Success: Processed booking for '{client_name}'.")

    def undo_action(self):
        """Reverses the last recorded action using the stack (LIFO)."""
        if not self.action_stack:
            print("Error: No actions to undo.")
            return
        
        last_action, client_name = self.action_stack.pop()
        
        if last_action == 'add':
            # To undo an 'add', we remove the client from the right end of the queue
            if self.booking_queue and self.booking_queue[-1] == client_name:
                self.booking_queue.pop()
                print(f"Undo Success: Reversed the booking addition for '{client_name}'.")
        
        elif last_action == 'process':
            # To undo a 'process', we put the client back at the front of the queue
            self.booking_queue.appendleft(client_name)
            print(f"Undo Success: Reversed the processing of '{client_name}'. Placed back in queue.")

    # --- TREE OPERATIONS ---
    
    def display_equipment(self, node=None, indent=""):
        """Recursively displays the equipment tree."""
        if node is None:
            node = self.equipment_tree
            print("\n--- Equipment Hierarchy ---")
            
        if isinstance(node, dict):
            for key, value in node.items():
                print(f"{indent}📂 {key}")
                self.display_equipment(value, indent + "  ")
        elif isinstance(node, list):
            for item in node:
                print(f"{indent}📸 {item}")

    # --- GRAPH OPERATIONS ---
    
    def display_locations(self):
        """Displays the shooting locations and their connected paths."""
        print("\n--- Shooting Location Map ---")
        for location, connections in self.location_graph.items():
            print(f"📍 {location} connects to:")
            for connected_loc in connections:
                print(f"    -> {connected_loc}")


# --- MENU-DRIVEN INTERFACE ---
def main():
    system = CameraBookingSystem()
    
    while True:
        print("\n" + "="*40)
        print(" CAMERA BOOKING & MEDIA MANAGEMENT ")
        print("="*40)
        print("1. Add Booking Request")
        print("2. Process Next Booking")
        print("3. Undo Last Action")
        print("4. View Equipment Inventory (Tree)")
        print("5. View Shooting Locations (Graph)")
        print("6. View Current Queue")
        print("7. Exit")
        
        choice = input("\nEnter your choice (1-7): ")
        
        if choice == '1':
            client = input("Enter client name: ")
            system.add_booking(client)
        
        elif choice == '2':
            system.process_booking()
            
        elif choice == '3':
            system.undo_action()
            
        elif choice == '4':
            system.display_equipment()
            
        elif choice == '5':
            system.display_locations()
            
        elif choice == '6':
            print(f"\nCurrent Booking Queue: {list(system.booking_queue)}")
            
        elif choice == '7':
            print("Exiting system. Goodbye!")
            break
            
        else:
            print("Invalid input! Please select a valid option from 1 to 7.")

if __name__ == "__main__":
    main()