from datetime import datetime

# university_graph: Adjacency list (dictionary of lists) representing locations and distances
# Each key is a location, and the value is a list of tuples (neighbor, distance) 
university_graph = {
    'Library': [('Hall', 250), ('Lab', 700), ('Office', 800)],
    'Hall': [('Library', 250), ('Cafeteria', 150)],
    'Cafeteria': [('Hall', 150), ('Office', 500)],
    'Lab': [('Library', 700), ('Office', 200)],
    'Office': [('Library', 800), ('Lab', 200), ('Cafeteria', 500), ('Gate', 100)],
    'Gate': [('Office', 100)]
}

# Priority values
priority_map = {
    'mandatory': 1,
    'high-profile': 2,
    'optional': 3
}

# Custom priority queue (lower number = higher priority)
event_list = []

def add_event_manually_sorted(event):
    event_list.append(event)
    # Sort by priority (ascending), so higher priority is first
    event_list.sort(key=lambda x: x['priority_value'])

def schedule_event():
    if event_list:
        print("\n--- Scheduled Events ---")
        for idx, e in enumerate(event_list, start=1):
            print(f"{idx}. ID: {e['event_id']}, Type: {e['type']}, Priority: {e['priority']}, "
                  f"Location: {e['location']}, Time: {e['start']} - {e['end']}")
    else:
        print("\nNo events scheduled yet.")

    choice = input("\nDo you want to schedule a new event? (yes/no): ").strip().lower()
    if choice != 'yes':
        return

    event_id = input("Enter event ID: ")
    event_type = input("Enter event type (class/seminar/meeting): ")
    priority = input("Enter priority (mandatory/optional/high-profile): ").lower()
    location = input("Enter location (Hall/Lab/Office/Cafeteria/Library): ").title()
    start_time = input("Enter start time (HH:MM): ")
    end_time = input("Enter end time (HH:MM): ")

    if location not in university_graph:
        print("Invalid location!")
        return

    priority_value = priority_map.get(priority, 3)
    event = {
        'priority_value': priority_value,
        'event_id': event_id,
        'type': event_type,
        'priority': priority,
        'location': location,
        'start': start_time,
        'end': end_time
    }
    add_event_manually_sorted(event)
    print("Event scheduled successfully!\n")



#shortest-path algorithm
def Caldistance(start, end):
    distances = {node: float('inf') for node in university_graph}
    distances[start] = 0
    pq = [(0, start)]
    prev = {node: None for node in university_graph}

# Dijkstra's algorithm to find the shortest path
    while pq:
        curr_dist, curr_node = pq.pop(0)
        for neighbor, weight in university_graph[curr_node]:
            new_dist = curr_dist + weight
            if new_dist < distances[neighbor]:
                distances[neighbor] = new_dist
                prev[neighbor] = curr_node
                pq.append((new_dist, neighbor))
        pq.sort()

    path, node = [], end
    while node:
        path.insert(0, node)
        node = prev[node]
    return path, distances[end]


def navigation_request():
    start = input("Enter starting location: ").title()
    end = input("Enter destination: ").title()

    if start not in university_graph or end not in university_graph:
        print("Invalid locations.")
        return
#Display final result for shortest path
    path, distance = Caldistance(start, end)
    print(f"Shortest path: {' -> '.join(path)} (Distance: {distance} meters)\n")



# Room availability check
# Initialize room schedule dictionary
room_schedule = {loc: [] for loc in university_graph if loc != 'Gate'}

def check_room_availability():
    location = input("Enter room location to check: ").title()
    check_time = input("Enter time (HH:MM): ")

    if location not in room_schedule:
        print("Invalid location.")
        return

    is_occupied = False
    check_time_obj = datetime.strptime(check_time, '%H:%M')

    for event in event_list:
        if event['location'] == location:
            start = datetime.strptime(event['start'], '%H:%M')
            end = datetime.strptime(event['end'], '%H:%M')
            if start <= check_time_obj <= end:
                print(f"Room is occupied by Event ID: {event['event_id']} ({event['type']}) from {event['start']} to {event['end']}")
                is_occupied = True
                break

    if not is_occupied:
        print("Room is available.\n")



# Main System Menu
def main():
    while True:
        print("\n===== University Campus System =====")
        print("01 - Schedule & Manage Event")
        print("02 - Navigation Request")
        print("03 - Room Facility Availability Check")
        print("00 - Exit")
        choice = input("Enter option (01/02/03/00): ")

        if choice == "01":
            schedule_event()
        elif choice == "02":
            navigation_request()
        elif choice == "03":
            check_room_availability()
        elif choice == "00":
            print("Exiting system. Goodbye!")
            break
        else:
            print("Invalid option. Please try again.")

main()
