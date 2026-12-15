def tower_of_hanoi(n, source, auxiliary, destination):
    if n == 1:
        print(f"Move disk 1 from {source} to {destination}")
        return

    # Move n-1 disks from source to auxiliary using destination as buffer
    tower_of_hanoi(n - 1, source, destination, auxiliary)

    # Move the nth (largest) disk from source to destination
    print(f"Move disk {n} from {source} to {destination}")

    # Move n-1 disks from auxiliary to destination using source as buffer
    tower_of_hanoi(n - 1, auxiliary, source, destination)


# Example Usage
n = 3  # Number of disks
tower_of_hanoi(n, 'A', 'B', 'C')
