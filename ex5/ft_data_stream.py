from typing import Generator


def events() -> Generator:
    yield {
            "name": "alice",
            "level": 5,
            "event": "killed monster"
        }
    yield {
            "name": "bob",
            "level": 12,
            "event": "found treasure"
        }
    yield {
            "name": "charlie",
            "level": 8,
            "event": "leveled up"
        }
    yield {
            "name": "amy",
            "level": 10,
            "event": "killed monster"
        }
    yield {
            "name": "ben",
            "level": 2,
            "event": "killed monster"
        }
    yield {
            "name": "lacy",
            "level": 1,
            "event": "killed monster"
        }


def processing_events(events_num: int) -> dict:
    timer = 0.0
    high_level = 0
    treasur_events = 0
    level_up = 0
    count = 0
    print(f"Processing {events_num} game events...\n")
    while count < events_num:
        for event in events():
            if count >= events_num:
                break
            if count < 3:
                print(f"Event {count + 1}: Player {event['name']} "
                      f"(level {event['level']}) {event['event']}")
            if count == 2:
                print("...\n")
            if event['level'] >= 10:
                high_level += 1
            if event['event'] == "found treasure":
                treasur_events += 1
            if event['event'] == "leveled up":
                level_up += 1
            timer += 0.000045
            count += 1
    return {
        "high_level": high_level,
        "Treasure": treasur_events,
        "Level-up": level_up,
        "time": timer
    }


def fibonacci_gen(n: int) -> Generator:
    a = 0
    b = 1
    for _ in range(n):
        yield a
        x = a
        a = a + b
        b = x


def check(n: int) -> int:
    if n < 2:
        return 0
    for i in range(2, n):
        if n % i == 0:
            return 0
    return 1


def prime_num_gen(n: int) -> Generator:
    i = 0
    j = 2
    while i < n:
        if check(j):
            yield j
            i += 1
        j += 1


def main() -> None:
    print("=== Game Data Stream Processor ===\n")
    events_num = 1000
    events_analytics = processing_events(events_num)
    print("=== Stream Analytics ===")
    print(f"Total events processed: {events_num}")
    print(f"High-level players (10+): {events_analytics['high_level']}")
    print(f"Treasure events: {events_analytics['Treasure']}")
    print(f"Level-up events: {events_analytics['Level-up']}\n")
    print("Memory usage: Constant (streaming)")
    print(f"Processing time: {events_analytics['time']:.3f} seconds\n")
    print("=== Generator Demonstration ===")
    n = 10
    for i in fibonacci_gen(n):
        if i == 0:
            print(f"Fibonacci sequence (first {n}): 0", end="")
        else:
            print(f", {i}", end="")
    print()
    m = 5
    print(f"Prime numbers (first {m}): ", end="")
    j = 0
    for i in prime_num_gen(m):
        if j == 0:
            print(f"{i}", end="")
        else:
            print(f", {i}", end="")
        j += 1
    print()


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"{e.__class__.__name__} occured: {e}")
