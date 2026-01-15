
events = {
    "Rolling a die and tossing a coin": "independent",
    "Drawing two cards without replacement": "dependent",
    "Getting heads and tails in a single coin toss": "mutually exclusive",
    "Drawing a red card and a king from a deck": "not mutually exclusive"
}

print("Guess the type of event")
print("Options: independent / dependent / mutually exclusive / not mutually exclusive\n")

score = 0

for event, correct_answer in events.items():
    print("Event:", event)
    user_answer = input("Enter event type: ").lower()

    if user_answer == correct_answer:
        print("Correct!\n")
        score += 1
    else:
        print(f"Wrong! Correct answer is: {correct_answer}\n")

print(f"Your score: {score} out of {len(events)}")
