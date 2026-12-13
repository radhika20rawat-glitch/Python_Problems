def tower_of_hanoi(n, source, auxiliary, destination):
    if n == 1:
        print(f"Move disk 1 from {source} to {destination}")
        return

    tower_of_hanoi(n - 1, source, destination, auxiliary)
    print(f"Move disk {n} from {source} to {destination}")
    tower_of_hanoi(n - 1, auxiliary, source, destination)

try:
    disks = int(input("Enter number of disks: "))
    if disks <= 0:
        print("Number of disks must be positive.")
    else:
        print("Sequence of moves:")
        tower_of_hanoi(disks, "A", "B", "C")
        print("Total moves:", 2 ** disks - 1)
except ValueError:
    print("Please enter a valid integer.")
