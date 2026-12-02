"""Tower of Hanoi Solver"""
import sys


def display_pegs(pegs: dict[str, list[int]], max_disks: int) -> None:
    """Render each peg's current disk stack using asterisks."""
    width = max_disks + 2
    for peg_name in ("A", "B", "C"):
        stack_str = ", ".join("*" * disk for disk in pegs[peg_name]) if pegs[peg_name] else "(empty)"
        print(f"    Peg {peg_name}: {stack_str:<{width * 3}}")


def solve_hanoi(
    n: int,
    source: str,
    target: str,
    spare: str,
    pegs: dict[str, list[int]],
    max_disks: int,
    stats: list[int],
) -> None:
    """Recursively move n disks from source to target using spare."""
    if n == 0:
        return

    solve_hanoi(n - 1, source, spare, target, pegs, max_disks, stats)

    # Move the top disk from source peg to target peg
    disk = pegs[source].pop()
    if pegs[target] and pegs[target][-1] < disk:
        raise ValueError(f"Invalid move: cannot place disk {disk} onto disk {pegs[target][-1]}")
    pegs[target].append(disk)

    stats[0] += 1
    disk_visual = "*" * disk
    print(f"Move {stats[0]}: Disk {disk} ({disk_visual}) from {source} -> {target}")
    display_pegs(pegs, max_disks)

    solve_hanoi(n - 1, spare, target, source, pegs, max_disks, stats)


def main() -> None:
    """Run the interactive Tower of Hanoi solver."""
    try:
        raw_input_val = input("Enter the number of disks: ").strip()
        num_disks = int(raw_input_val)
        if num_disks < 0:
            print("Please enter a non-negative integer.")
            return
    except ValueError:
        print("Invalid input. Please enter a whole number.")
        return

    # Initialize peg A with largest disk at index 0 and smallest (1) at the top (-1)
    pegs: dict[str, list[int]] = {
        "A": list(range(num_disks, 0, -1)),
        "B": [],
        "C": [],
    }
    moves_executed = [0]

    print(f"\nInitial state (Recursion limit: {sys.getrecursionlimit()}):")
    display_pegs(pegs, num_disks)
    print("-" * 50)

    try:
        solve_hanoi(num_disks, "A", "C", "B", pegs, num_disks, moves_executed)
    except RecursionError as exc:
        print(f"\nError after {moves_executed[0]} moves: {exc}")
        return

    print("-" * 50)
    print(f"Total moves executed: {moves_executed[0]}")


if __name__ == "__main__":
    main()