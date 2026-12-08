import argparse


def positive_int(value):
    try:
        number = int(value)
    except ValueError:
        raise argparse.ArgumentTypeError("must be an integer")
    if number <= 0:
        raise argparse.ArgumentTypeError("must be a positive integer")
    return number


parser = argparse.ArgumentParser(description="Create a balanced task deadline plan.")
parser.add_argument("--tasks", type=positive_int, required=True)
parser.add_argument("--days", type=positive_int, required=True)
args = parser.parse_args()

base, extra = divmod(args.tasks, args.days)
for day in range(1, args.days + 1):
    count = base + (day <= extra)
    print(f"Day {day}: {count} task{'s' if count != 1 else ''}")

print(f"Total: {args.tasks} tasks")
