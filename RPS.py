import random

def player(prev_play, opponent_history=[]):
    # Save opponent history
    if prev_play:
        opponent_history.append(prev_play)

    # First move
    if len(opponent_history) == 0:
        return "R"

    # Helper: counter move
    def counter(move):
        return {"R": "P", "P": "S", "S": "R"}[move]

    # ----- Strategy 1: Frequency Counter (beats Quincy) -----
    if len(opponent_history) >= 5:
        most_common = max(set(opponent_history), key=opponent_history.count)
        return counter(most_common)

    # ----- Strategy 2: Pattern Prediction (beats Abbey & Kris) -----
    if len(opponent_history) >= 3:
        last_three = "".join(opponent_history[-3:])
        patterns = {}

        for i in range(len(opponent_history) - 3):
            seq = "".join(opponent_history[i:i+3])
            next_move = opponent_history[i+3]
            if seq == last_three:
                patterns[next_move] = patterns.get(next_move, 0) + 1

        if patterns:
            predicted = max(patterns, key=patterns.get)
            return counter(predicted)

    # ----- Strategy 3: Anti-Mrugesh (counter their counter) -----
    last = opponent_history[-1]
    predicted_counter = counter(last)
    return counter(predicted_counter)
