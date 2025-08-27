def player(prev_play, opponent_history=[]):
    if prev_play != "":
        opponent_history.append(prev_play)

    guess = "R"

    if len(opponent_history) > 2:
        last_two = "".join(opponent_history[-2:])
        possible_moves = ["R", "P", "S"]
        counts = {move:0 for move in possible_moves}
        
        for i in range(len(opponent_history)-2):
            if "".join(opponent_history[i:i+2]) == last_two:
                next_move = opponent_history[i+2]
                counts[next_move] += 1

        prediction = max(counts, key=counts.get)

        if prediction == "R":
            guess = "P"
        elif prediction == "P":
            guess = "S"
        else:
            guess = "R"

    return guess
