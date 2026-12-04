def tower_of_hanoi(n, source, auxiliary, destination):
    if n <= 0:
        print("Please enter a positive number of disks (N >= 1).")
        return
    # Base case
    if n == 1:
        print(f"Move disk 1 from {source} to {destination}")
        return
    # Recursive case
    tower_of_hanoi(n - 1, source, destination, auxiliary)
    print(f"Move disk {n} from {source} to {destination}")
    tower_of_hanoi(n - 1, auxiliary, source, destination)


# Test Case 1: User input
disks = int(input("Enter number of disks: "))
if disks >= 1:
    print(f"Moves for {disks} disks:")
tower_of_hanoi(disks, "A", "B", "C")

# Test Case 2: Boundary case (1 disk)
print("\nBoundary test (1 disk):")
tower_of_hanoi(1, "A", "B", "C")