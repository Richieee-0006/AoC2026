from pathlib import Path

INPUT_PATH = Path(__file__).resolve().parents[2] / "inputs" / "02-12-2026.txt"


class Node:
    def __init__(self, data) -> None:
        self.data = data
        self.next = None


class CircularLinkedList:
    def __init__(self) -> None:
        self.head = None

    def append(self, data) -> None:
        new_node = Node(data)
        if not self.head:
            # Pointing back to itself
            new_node.next = new_node
            self.head = new_node
        else:
            current = self.head
            while current.next != self.head:
                current = current.next
            current.next = new_node

            # Pointing back to the head
            new_node.next = self.head

    def move(self) -> Node:
        current = self.head
        self.head = self.head.next
        return current.next.data

    def here(self) -> Node:
        return self.head.data


def solve(
    source: str | None = None, *, waypoints: CircularLinkedList | None = None
) -> int:
    if not isinstance(waypoints, CircularLinkedList):
        waypoints = CircularLinkedList()
        waypoints.append("r")
        waypoints.append("o")
        waypoints.append("y")
        waypoints.append("g")
        waypoints.append("b")
        waypoints.append("v")

    assert isinstance(source, str), "Need string"
    waypoint = waypoints.here()
    distance = 0
    for idx, letter in enumerate(source):
        if idx >= 0:  # noqa: SIM102
            if letter == waypoint:
                distance += 6
                print(distance, end=" -> ")
                continue
        while letter != waypoint:
            waypoint = waypoints.move()
            distance += 1
            print(distance, end=" -> ")
    print()
    return distance


def main() -> None:
    with open(INPUT_PATH, "r", encoding="UTF-8") as f:
        source = f.read().strip()
        print(solve(source))


if __name__ == "__main__":
    main()
