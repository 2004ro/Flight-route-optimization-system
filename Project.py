# Remote: https://github.com/2004ro/Flight-route-optimization-system.git
import tkinter as tk
from tkinter import messagebox, simpledialog
from tkinter import ttk
from PIL import Image, ImageTk
import heapq
import matplotlib.pyplot as plt
import networkx as nx

class Passenger:
    def __init__(self, name, age, phone, source_airport, destination_airport):
        self.name = name
        self.age = age
        self.phone = phone
        self.source_airport = source_airport
        self.destination_airport = destination_airport  

class ListNode:
    def __init__(self, passenger):
        self.passenger = passenger
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def add_passenger(self, passenger):
        new_node = ListNode(passenger)
        if not self.head:
            self.head = new_node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node

    def find_passenger(self, passenger_name):
        current = self.head
        while current:
            if current.passenger.name == passenger_name:
                return current.passenger
            current = current.next
        return None

class Queue:
    def __init__(self):
        self.items = []

    def enqueue(self, item):
        self.items.append(item)

    def dequeue(self):
        if not self.is_empty():
            return self.items.pop(0)
        return None

    def is_empty(self):
        return len(self.items) == 0

class Graph:
    def __init__(self):
        self.vertices = {}

    def add_vertex(self, name):
        self.vertices[name] = {}

    def add_edge(self, src, dest, weight):
        self.vertices[src][dest] = weight
        self.vertices[dest][src] = weight

def dijkstra(graph, start):
    distances = {vertex: float('inf') for vertex in graph.vertices}
    distances[start] = 0
    priority_queue = [(0, start)]

    while priority_queue:
        current_distance, current_vertex = heapq.heappop(priority_queue)

        if current_distance > distances[current_vertex]:
            continue

        for neighbor, weight in graph.vertices[current_vertex].items():
            distance = current_distance + weight

            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(priority_queue, (distance, neighbor))

    return distances

def list_all_airports(graph):
    airport_mapping = {
        "AMD": "Ahmedabad", "BBI": "Bhubaneswar", "BLR": "Bengaluru",
        "BOM": "Mumbai", "CCU": "Kolkata", "DEL": "Delhi", 
        "GOI": "Goa", "HYD": "Hyderabad",
        "IXB": "Bagdogra", "IXC": "Chandigarh", "JAI": "Jaipur",
        "LKO": "Lucknow", "MAA": "Chennai", "PAT": "Patna","PNQ": "Pune", "RJA": "Raipur", "RPR": "Raipur",
        "SXR": "Srinagar", "TRV": "Thiruvananthapuram" ,"VNS": "Varanasi",
    }

    reverse_mapping = {v: k for k, v in airport_mapping.items()}
    airports = list(graph.vertices.keys())
    formatted_airports = "\n".join(
        f"{i + 1}. {airport} ({reverse_mapping.get(airport, 'N/A')})"
        for i, airport in enumerate(airports)
    )
    return formatted_airports


def show_flight_map(graph):
    lines = ["*" * 60, "        Flight Map", "       ------------------", "-" * 50]

    for airport, connections in graph.vertices.items():
        line = f"\n{airport} =>"

        for neighbor, weight in connections.items():
            line += f"\n\t{neighbor:<25} {weight}"

        lines.append(line)

    lines.extend(["-" * 50, "-" * 50])
    return "\n".join(lines)

def get_shortest_distance(graph, source, destination):
    source_name = get_airport_name(source.upper())
    destination_name = get_airport_name(destination.upper())

    if not source_name or not destination_name:
        return "Invalid airport code(s). Please enter valid codes."

    distances = dijkstra(graph, source_name)

    if destination_name not in distances:
        return f"No path found from {source_name} to {destination_name}."

    distance = distances[destination_name]
    return f"SHORTEST DISTANCE FROM {source_name} TO {destination_name} IS {distance}KM"

def get_shortest_time(graph, source, destination):
    source_name = get_airport_name(source.upper())
    destination_name = get_airport_name(destination.upper())

    if not source_name or not destination_name:
        return "Invalid airport code(s). Please enter valid codes."

    distances = dijkstra(graph, source_name)

    if destination_name not in distances:
        return f"No path found from {source_name} to {destination_name}."

    shortest_path = get_shortest_path_distance(graph, source_name, destination_name)
    total_time = (len(shortest_path) - 1) * 5
    return f"TIME FROM {source_name} TO {destination_name} IS {total_time} MINUTES"

def get_shortest_path_distance(graph, source, destination):
    distances = dijkstra(graph, source)
    path = [destination]
    current_vertex = destination

    while current_vertex != source:
        for neighbor, weight in graph.vertices[current_vertex].items():
            if distances[current_vertex] == distances[neighbor] + weight:
                path.append(neighbor)
                current_vertex = neighbor

    return path[::-1]

def showpath(graph, source, destination):
    source_name = get_airport_name(source.upper())
    destination_name = get_airport_name(destination.upper())

    if not source_name or not destination_name:
        return "Invalid airport code(s). Please enter valid codes."

    path_distance = get_shortest_path_distance(graph, source_name, destination_name)
    path_airports = path_distance
    path_airports = [airport for airport in path_airports if airport]

    return path_airports

def is_valid_airport(graph, input_value, input_type):
    if input_type == "code":
        return get_airport_name(input_value) in graph.vertices
    return False
def get_airport_name(airport_code):
    airport_mapping = {
    "AMD": "Ahmedabad",
    "BBI": "Bhubaneswar",
    "BHO": "Bhopal",
    "BLR": "Bengaluru",
    "BOM": "Mumbai",
    "CCU": "Kolkata",
    "COK": "Kochi",
    "DEL": "Delhi",
    "DMU": "Dimapur",
    "GAU": "Guwahati",
    "GOI": "Goa",
    "HYD": "Hyderabad",
    "IMF": "Imphal",
    "IXA": "Agartala",
    "IXB": "Bagdogra",
    "IXC": "Chandigarh",
    "IXM": "Madurai",
    "IXR": "Ranchi",
    "JAI": "Jaipur",
    "JDH": "Jodhpur",
    "JLR": "Jabalpur",
    "LKO": "Lucknow",
    "MAA": "Chennai",
    "PAT": "Patna",
    "PNQ": "Pune",
    "RJA": "Raipur",
    "RPR": "Raipur",
    "SHL": "Shillong",
    "SXR": "Srinagar",
    "TIR": "Tirupati",
    "TRV": "Thiruvananthapuram",
    "UDR": "Udaipur",
    "VGA": "Vijayawada",
    "VNS": "Varanasi",
}

    return airport_mapping.get(airport_code, None)

def draw_flight_graph(graph):
    G = nx.Graph()
    for airport, connections in graph.vertices.items():
        for neighbor, weight in connections.items():
            G.add_edge(airport, neighbor, weight=weight)

    pos = nx.spring_layout(G)
    labels = nx.get_edge_attributes(G, 'weight')
    labels = {k: f"{v}KM" for k, v in labels.items()}
    nx.draw(G, pos, with_labels=True, node_size=500, font_size=8, font_color='black', font_weight='bold')
    nx.draw_networkx_edge_labels(G, pos, edge_labels=labels, font_size=6)
    plt.title("Flight Route Optimization System")
    plt.show()

def fareCalculator(graph, source, destination):
    source_name = get_airport_name(source.upper())
    destination_name = get_airport_name(destination.upper())

    if not source_name or not destination_name:
        return "Invalid airport code(s). Please enter valid codes."

    path_distance = get_shortest_path_distance(graph, source_name, destination_name)
    num_airports = len(path_distance)

    if num_airports == 0:
        return f"No path found from {source_name} to {destination_name}."

    fare = 20 + (num_airports - 1) * 1500
    return f"FARE FROM {source_name} TO {destination_name}  {fare} RUPEES"


class TicketBookingSystem:
    def __init__(self, total_tickets):
        self.total_tickets = total_tickets
        self.available_tickets = total_tickets
        self.passenger_records = LinkedList()
        self.waitlist = Queue()
        self.passenger_details = {}

    def book_tickets(self, num_tickets, passengers):
        if num_tickets <= self.available_tickets:
            for i in range(num_tickets):
                passenger = passengers[i]
                passenger_name = passenger.name
                self.add_passenger(passenger)
                ticket_number = f"Ticket {i + 1}"
                self.passenger_details[passenger_name] = {
                    'ticket_number': ticket_number,
                    'source_airport': passenger.source_airport,
                    'destination_airport': passenger.destination_airport
                }
            self.available_tickets -= num_tickets
            return True, []
        else:
            waiting_list = passengers[self.available_tickets:]
            for i in range(self.available_tickets):
                passenger = passengers[i]
                passenger_name = passenger.name
                self.add_passenger(passenger)
                ticket_number = f"Ticket {i + 1}"
                self.passenger_details[passenger_name] = {
                    'ticket_number': ticket_number,
                    'source_airport': passenger.source_airport,
                    'destination_airport': passenger.destination_airport
                }
            self.available_tickets = 0
            self.waitlist.enqueue(waiting_list)
            return False, waiting_list

    def check_ticket_availability(self):
        return self.available_tickets

    def get_passenger_details(self, passenger_name):
        current = self.passenger_records.head
        while current:
            if current.passenger.name == passenger_name:
                passenger_age = current.passenger.age
                passenger_phone = current.passenger.phone
                ticket_details = self.passenger_details.get(passenger_name, {}).get('ticket_number', '')
                return passenger_name, passenger_age, passenger_phone, ticket_details
            current = current.next
        return "Passenger not found"
    def add_passenger(self, passenger):
        new_node = ListNode(passenger)
        if not self.passenger_records.head:
            self.passenger_records.head = new_node
        else:
            current = self.passenger_records.head
            while current.next:
                current = current.next
            current.next = new_node

    def process_waiting_list(self, num_tickets):
        passengers_to_book = []
        for _ in range(num_tickets):
            if not self.waitlist.is_empty():
                passengers_to_book.append(self.waitlist.dequeue())

        if passengers_to_book:
            for passenger in passengers_to_book:
                self.passenger_records.add_passenger(passenger)
            self.available_tickets += num_tickets
            return True, []
        else:
            return False, []

    def add_to_waitlist(self, passenger_names):
        for name in passenger_names:
            passenger = self.passenger_records.find_passenger(name)
            if passenger:
                self.waitlist.enqueue(passenger)
            else:
                print(f"Passenger '{name}' not found in records.")

class NodesEdgesPage(ttk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        label = ttk.Label(self, text="Nodes and Edges", font=("Helvetica", 16, "bold"))
        label.pack(pady=10)

        self.text_area = tk.Text(self, height=25, width=80)
        self.text_area.pack(pady=10)

        button_back = ttk.Button(self, text="Back to Home", command=self.go_to_start_page)
        button_back.pack(pady=30)

        self.display_nodes_edges()

    def display_nodes_edges(self):
        graph = self.controller.flight_graph

        nodes_info = "Nodes:\n"
        for airport in graph.vertices:
            nodes_info += f"- {airport}\n"

        edges_info = "\nEdges:\n"
        for airport, connections in graph.vertices.items():
            for neighbor, weight in connections.items():
                if airport < neighbor:  # To avoid duplicate edge printing
                    edges_info += f"- {airport} to {neighbor} (Weight: {weight}KM)\n"

        full_info = nodes_info + edges_info
        self.text_area.delete(1.0, tk.END)
        self.text_area.insert(tk.END, full_info)

    def go_to_start_page(self):
        self.controller.show_frame("StartPage")


class TicketBookingPage(ttk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        label = ttk.Label(self, text="Ticket Booking", font=("Helvetica", 16, "bold"))
        label.pack(pady=10)
        self.airports_text_widget = tk.Text(self, height=20, width=60) 
        self.airports_text_widget.pack(pady=10)
        self.source_airport_entry = ttk.Entry(self, width=20)
        ttk.Label(self, text="Enter Source airport Code:").pack()
        self.source_airport_entry.pack(pady=5)

        self.destination_airport_entry = ttk.Entry(self, width=20)
        ttk.Label(self, text="Enter Destination airport Code:").pack()
        self.destination_airport_entry.pack(pady=5)
        button_book_tickets = ttk.Button(self, text="Book Tickets", command=self.book_tickets)
        button_book_tickets.pack(pady=10)

    def show_airports(self):
        airports = list_all_airports(self.controller.flight_graph)
        self.airports_text_widget.delete(1.0, tk.END)
        self.airports_text_widget.insert(tk.END, airports)

    def book_tickets(self, num_tickets, passengers):
        if num_tickets <= self.available_tickets:
            for i in range(num_tickets):
                passenger = passengers[i]
                passenger_name = passenger.name
                self.passenger_records.add_passenger(passenger)
                self.passenger_details[passenger_name] = f"Ticket {i + 1}"
            self.available_tickets -= num_tickets
            self.controller.ticket_booking_system.passenger_details = self.passenger_details

            return True, []
        else:
            waiting_list = passengers[self.available_tickets:]
            for i in range(self.available_tickets):
                passenger = passengers[i]
                passenger_name = passenger.name
                self.passenger_records.add_passenger(passenger)
                self.passenger_details[passenger_name] = f"Ticket {i + 1}"
            self.available_tickets = 0
            self.waitlist.enqueue(waiting_list)
            self.controller.ticket_booking_system.passenger_details = self.passenger_details

            return False, waiting_list
        
    def add_passenger(self, passenger):
     for i in range(self.total_tickets - self.available_tickets, self.total_tickets):
        passenger_name = passenger.name
        ticket_number = f"Ticket {i + 1}"
        self.passenger_details[passenger_name] = {
            'ticket_number': ticket_number,
            'source_airport': passenger.source_airport,
            'destination_airport': passenger.destination_airport
        }

        new_node = ListNode(passenger)
        if not self.passenger_records.head:
            self.passenger_records.head = new_node
        else:
            current = self.passenger_records.head
            while current.next:
                current = current.next
            current.next = new_node



class BookingHistoryPage(ttk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        self.tree = ttk.Treeview(self)
        self.tree["columns"] = ("Ticket Number", "Passenger Name", "Source airport", "Destination airport", "Fare")

        self.load_booking_history()

        button_show_details = ttk.Button(self, text="Show Details", command=self.show_ticket_details)
        button_show_details.pack(pady=10)

        button_back = ttk.Button(self, text="Back to Home", command=self.go_to_start_page)
        button_back.pack(pady=10)

        self.text_widget = tk.Text(self, height=10, width=50)
        self.text_widget.pack(pady=10)

    def load_booking_history(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        passenger_details = self.controller.ticket_booking_system.passenger_details

        if passenger_details:
            for passenger_name, details in passenger_details.items():
                ticket_number = details.get('ticket_number', '')
                source_airport = details.get('source_airport', '')
                destination_airport = details.get('destination_airport', '')
                fare = fareCalculator(self.controller.flight_graph, source_airport, destination_airport).split()[-2]  # Extract fare from the fareCalculator result
                self.tree.insert("", "end", values=(ticket_number, passenger_name, source_airport, destination_airport, fare))

            self.tree.pack(pady=10)

    def show_ticket_details(self):
        passenger_details = self.controller.ticket_booking_system.passenger_details

        if passenger_details:
            details_text = ""
            for passenger_name, details in passenger_details.items():
                if isinstance(details, dict):
                    ticket_number = details.get('ticket_number', '')
                    source_airport = details.get('source_airport', '')
                    destination_airport = details.get('destination_airport', '')
                    fare = fareCalculator(self.controller.flight_graph, source_airport, destination_airport).split()[-2] 
                    passenger_name, passenger_age, passenger_phone, _ = self.controller.ticket_booking_system.get_passenger_details(passenger_name)

                    details_text += f"Ticket Number: {ticket_number}\n"
                    details_text += f"Passenger Name: {passenger_name}\n"
                    details_text += f"Age: {passenger_age}\n"
                    details_text += f"Phone Number: {passenger_phone}\n"
                    details_text += f"Source airport: {source_airport}\n"
                    details_text += f"Destination airport: {destination_airport}\n"
                    details_text += f"Fare: {fare} RUPEES\n\n"
                else:
                    details_text += f"Ticket Number: {details}\n"
                    details_text += f"No additional details available.\n\n"

            if details_text:
                self.text_widget.delete(1.0, tk.END)
                self.text_widget.insert(tk.END, details_text)
            else:
                messagebox.showinfo("No Tickets", "No tickets to display details.")
        else:
            messagebox.showinfo("No Tickets", "No tickets to display details.")

    def go_to_start_page(self):
        self.controller.show_frame("StartPage")

class SeatAvailabilityPage(ttk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        label = ttk.Label(self, text="Seat Availability", font=("Helvetica", 16, "bold"))
        label.pack(pady=10)

        button_check_availability = ttk.Button(self, text="Check Seat Availability", command=self.check_seat_availability)
        button_check_availability.pack(pady=10)

        button_back = ttk.Button(self, text="Back to Home", command=self.go_to_start_page)
        button_back.pack(pady=10)

    def check_seat_availability(self):
        available_tickets = self.controller.ticket_booking_system.check_ticket_availability()
        messagebox.showinfo("Seat Availability", f"Available Seats: {available_tickets}")

    def go_to_start_page(self):
        self.controller.show_frame("StartPage")

class flightApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Flight Route Optimization System")
        self.geometry("680x655")

        self.flight_graph = Graph()
        self.create_flight_map()
        self.ticket_booking_system = TicketBookingSystem(total_tickets=200)

        self.frames = {}
        for F in (TicketBookingPage, BookingHistoryPage, SeatAvailabilityPage, StartPage,NodesEdgesPage):
            frame = F(self, self)
            self.frames[F.__name__] = frame
            frame.grid(row=0, column=0, sticky="nsew")
        self.frames["StartPage"].ticket_booking_page = self.frames["TicketBookingPage"]

        self.show_frame("StartPage")

    def show_frame(self, page_name):
        frame = self.frames[page_name]
        frame.tkraise()

    def create_flight_map(self):
     for airport in [
        "Delhi", "Mumbai", "Bengaluru", "Chennai", "Hyderabad", "Kolkata",
        "Ahmedabad", "Goa", "Pune", "Lucknow", "Jaipur", "Patna", "Bhubaneswar",
        "Srinagar", "Chandigarh", "Thiruvananthapuram", "Varanasi", "Raipur",
        "Guwahati", "Bagdogra"
     ]:
        self.flight_graph.add_vertex(airport)

     edges = [
        ("Delhi", "Mumbai", 1400), ("Delhi", "Lucknow", 500), ("Delhi", "Jaipur", 280),
        ("Delhi", "Chandigarh", 260), ("Mumbai", "Pune", 150), ("Mumbai", "Goa", 580),
        ("Mumbai", "Ahmedabad", 520), ("Bengaluru", "Chennai", 350), ("Bengaluru", "Hyderabad", 570),
        ("Hyderabad", "Chennai", 630), ("Kolkata", "Patna", 580), ("Kolkata", "Guwahati", 970),
        ("Kolkata", "Bhubaneswar", 440), ("Ahmedabad", "Jaipur", 670), ("Ahmedabad", "Delhi", 950),
        ("Goa", "Hyderabad", 660), ("Pune", "Hyderabad", 560), ("Chennai", "Thiruvananthapuram", 770),
        ("Lucknow", "Varanasi", 320), ("Varanasi", "Patna", 240), ("Bhubaneswar", "Raipur", 550),
        ("Guwahati", "Bagdogra", 430)
     ]

     for src, dest, dist in edges:
        self.flight_graph.add_edge(src, dest, dist)
class StartPage(ttk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        self.ticket_booking_page = controller.frames["TicketBookingPage"]

        # Create canvas and set background
        self.canvas = tk.Canvas(self, width=680, height=655, highlightthickness=0, bd=0)
        self.canvas.pack(fill="both", expand=True)

        # Load new background image
        self.bg_image = Image.open("12.jpg").resize((680, 655))
        self.bg_photo = ImageTk.PhotoImage(self.bg_image)
        self.canvas.create_image(0, 0, image=self.bg_photo, anchor="nw")

        # Title
        self.canvas.create_text(327, 70, text="Welcome to Indian Airlines", font=("Helvetica", 30, "bold"), fill="white")

        # Load the image to be used in the scroll canvas
        self.scroll_bg_image = Image.open("14.jpg").resize((450, 365))
        self.scroll_bg_photo = ImageTk.PhotoImage(self.scroll_bg_image)

    # First define the scroll canvas
        self.output_scroll_canvas = tk.Canvas(self, width=450, height=365, highlightthickness=0, bd=0)
        self.output_scroll_canvas_id = self.canvas.create_window(40, 95, anchor="nw", window=self.output_scroll_canvas)

    #  to add the image to the scroll canvas
        self.output_scroll_canvas.create_image(0, 0, image=self.scroll_bg_photo, anchor="nw")
         
        # Create a window inside the scroll canvas to hold the text
        self.output_text_id = self.output_scroll_canvas.create_text(
            5, 5, anchor="nw", text="", font=("Helvetica", 12), fill="white", width=460
        )

        # Bind mousewheel to scroll
        self.output_scroll_canvas.bind_all("<MouseWheel>", self._on_mousewheel)


        # Buttons: place directly on canvas with no background frame
        self.create_buttons()
    def _on_mousewheel(self, event):
        self.output_scroll_canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")


    def create_buttons(self):
        # Button specifications
        button_specs = [
            ("List all airports", lambda: self.show_options("List all airports")),
            ("Nodes and Edges", lambda: self.show_options("Nodes and Edges")),
            ("Show the flight map", lambda: self.show_options("Show the flight map")),
            ("Ticket booking", lambda: self.show_options("Ticket booking")),
            ("Recent booking history", lambda: self.show_options("Recent booking history")),
            ("Check seat availability", lambda: self.show_options("Check seat availability")),
            ("Exit", self.controller.quit)
        ]

        # Place buttons on canvas without surrounding frame
        positions = [
            (150, 490), (327, 490), (500, 490),
            (150, 530), (327, 530), (500, 530),
            (327, 570)
        ]

        for (text, cmd), (x, y) in zip(button_specs, positions):
            btn = ttk.Button(self, text=text, command=cmd)
            self.canvas.create_window(x, y, window=btn, anchor="center")

    def show_options(self, option):
        output = ""

        if option == "List all airports":
            output = list_all_airports(self.controller.flight_graph)

        elif option == "Nodes and Edges":
           self.controller.show_frame("NodesEdgesPage")
           return

        elif option == "Show the flight map":
            draw_flight_graph(self.controller.flight_graph)
            return

        elif option == "Ticket booking":
            self.ticket_booking_page.show_airports()
            source_airport_code = tk.simpledialog.askstring("Source airport", "Enter the CODE OF SOURCE airport:", parent=self)
            destination_airport_code = tk.simpledialog.askstring("Destination airport", "Enter the CODE OF DESTINATION airport:", parent=self)
            output += f"Source airport: {get_airport_name(source_airport_code)}\n"
            output += f"Destination airport: {get_airport_name(destination_airport_code)}\n"
            output += get_shortest_distance(self.controller.flight_graph, source_airport_code, destination_airport_code) + "\n"
            output += get_shortest_time(self.controller.flight_graph, source_airport_code, destination_airport_code) + "\n"
            output += fareCalculator(self.controller.flight_graph, source_airport_code, destination_airport_code) + "\n"

            path_nodes = showpath(self.controller.flight_graph, source_airport_code, destination_airport_code)
            output += f"Path nodes: {' => '.join(path_nodes)}\n"

            confirm_booking = tk.messagebox.askquestion("Confirmation", "Do you want to confirm the booking?",parent=self)
            if confirm_booking == "yes":
                num_tickets = tk.simpledialog.askinteger("Number of Tickets", "Enter the number of tickets:", parent=self)
                passengers = []
                for _ in range(num_tickets):
                    name = tk.simpledialog.askstring("Passenger Name", "Enter passenger name:",parent = self)
                    age = tk.simpledialog.askstring("Passenger Age", "Enter passenger age:",parent = self)
                    phone = tk.simpledialog.askstring("Passenger Phone", "Enter passenger phone number:",parent = self)
                    passengers.append(Passenger(name, age, phone, source_airport_code, destination_airport_code))

                success, waiting_list = self.controller.ticket_booking_system.book_tickets(num_tickets, passengers)
                if success:
                    output += "Tickets booked successfully.\nTICKETS ARE SENT TO YOUR GIVEN NUMBER\n"
                else:
                    output += "Tickets not available. Added to waiting list.\n"

                success, _ = self.controller.ticket_booking_system.process_waiting_list(len(waiting_list))
                if success:
                    output += "Waiting list processed successfully.\n"

        elif option == "Recent booking history":
            self.controller.show_frame("BookingHistoryPage")
            return

        elif option == "Check seat availability":
            self.controller.show_frame("SeatAvailabilityPage")
            return

        # Update the output text
        self.output_scroll_canvas.itemconfig(self.output_text_id, text=output)
        self.output_scroll_canvas.configure(scrollregion=self.output_scroll_canvas.bbox("all"))


    def get_nodes_and_edges_info(self):
        nodes_info = "Nodes:\n"
        for airport in self.controller.flight_graph.vertices:
            nodes_info += f"- {airport}\n"

        edges_info = "\nEdges:\n"
        for airport, connections in self.controller.flight_graph.vertices.items():
            for neighbor, weight in connections.items():
                edges_info += f"- {airport} to {neighbor} (Weight: {weight}KM)\n"

        return nodes_info + edges_info


    
    def go_to_booking_history(self):
        self.controller.show_frame("BookingHistoryPage")
if __name__ == "__main__":  
    app = flightApp()
    app.mainloop()