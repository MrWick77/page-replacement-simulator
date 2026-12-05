POLICIES = ("FIFO", "LIFO", "LRU", "OPT", "CLOCK", "MRU")
PAGES = (7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2)
FRAME_COUNT = 3


def simulate(policy, pages, frame_count):
    if policy not in POLICIES:
        raise ValueError(f"Unknown policy: {policy}")
    if frame_count < 1:
        raise ValueError("Frame count must be at least one.")

    frames = [None] * frame_count if policy == "CLOCK" else []
    reference_bits = [0] * frame_count
    last_used = {}
    clock_hand = 0
    steps = []

    for position, page in enumerate(pages):
        victim = None

        if policy == "CLOCK":
            if page in frames:
                hit = True
                reference_bits[frames.index(page)] = 1
            else:
                hit = False
                if None in frames:
                    slot = clock_hand
                else:
                    while reference_bits[clock_hand]:
                        reference_bits[clock_hand] = 0
                        clock_hand = (clock_hand + 1) % frame_count
                    slot = clock_hand
                    victim = frames[slot]

                frames[slot] = page
                reference_bits[slot] = 1
                clock_hand = (slot + 1) % frame_count
        else:
            hit = page in frames
            if hit:
                if policy in ("LRU", "MRU"):
                    last_used[page] = position
            elif len(frames) < frame_count:
                frames.append(page)
                if policy in ("LRU", "MRU"):
                    last_used[page] = position
            else:
                if policy == "FIFO":
                    victim = frames[0]
                elif policy == "LIFO":
                    victim = frames[-1]
                elif policy == "LRU":
                    victim = min(frames, key=last_used.get)
                elif policy == "MRU":
                    victim = max(frames, key=last_used.get)
                else:
                    future_pages = pages[position + 1 :]

                    def next_use(page_in_memory):
                        try:
                            return future_pages.index(page_in_memory)
                        except ValueError:
                            return float("inf")

                    victim = max(frames, key=next_use)

                frames.remove(victim)
                frames.append(page)
                if policy in ("LRU", "MRU"):
                    del last_used[victim]
                    last_used[page] = position

        steps.append(
            {
                "page": page,
                "frames": tuple(frames) + (None,) * (frame_count - len(frames)),
                "result": "HIT" if hit else "FAULT",
                "victim": victim,
            }
        )

    return steps


def show_trace(policy, steps, frame_count):
    print(f"\n{policy}")
    print("Page:   " + " ".join(f"{step['page']:>4}" for step in steps))

    for slot in range(frame_count):
        values = [
            "-" if step["frames"][slot] is None else str(step["frames"][slot])
            for step in steps
        ]
        print(f"Frame {slot + 1}: " + " ".join(f"{value:>4}" for value in values))

    print("Result: " + " ".join(f"{step['result']:>4}" for step in steps))
    print(
        "Evict:  "
        + " ".join(
            f"{step['victim'] if step['victim'] is not None else '-':>4}"
            for step in steps
        )
    )
    faults = sum(step["result"] == "FAULT" for step in steps)
    print(f"Page faults: {faults}; hits: {len(steps) - faults}")
    return faults


def main():
    print(f"Reference string: {PAGES}; frames: {FRAME_COUNT}")
    results = {}

    for policy in POLICIES:
        steps = simulate(policy, PAGES, FRAME_COUNT)
        results[policy] = show_trace(policy, steps, FRAME_COUNT)

    print("\nPage-fault comparison")
    for policy, faults in results.items():
        print(f"{policy:>6}: {faults}")

    print("\nPractical choice: LRU is a strong general-purpose option.")
    print("Clock is a common lower-overhead approximation; OPT is a benchmark.")


if __name__ == "__main__":
    main()
