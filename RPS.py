# The example function below keeps track of the opponent's history and plays whatever the opponent played two plays ago. It is not a very good player so you will need to change the code to pass the challenge.

import random

def player(prev_play, opponent_history=[], player_history=[], guess_counter={"R": 0, "P": 0, "S": 0}, strategies=["counter"], strat_index=[0]):
    if prev_play:
        opponent_history.append(prev_play)
    if not opponent_history:
        return "R"
    def counter_move(move):
        return {"R": "P", "P": "S", "S": "R"}[move]
    def beat_frequency():
        if not opponent_history:
            return "R"
        most_common = max(set(opponent_history), key=opponent_history.count)
        return counter_move(most_common)
    def beat_last():
        return counter_move(opponent_history[-1])
    def beat_two_back():
        if len(opponent_history) < 2:
            return "R"
        return counter_move(opponent_history[-2])
    def markov():
        if len(opponent_history) < 2:
            return random.choice(["R", "P", "S"])
        transition_table = {"RR": 0, "RP": 0, "RS": 0,
                            "PR": 0, "PP": 0, "PS": 0,
                            "SR": 0, "SP": 0, "SS": 0}
        for i in range(len(opponent_history) - 2):
            key = "".join(opponent_history[i:i+2])
            if key in transition_table:
                transition_table[key] += 1
        prediction = max(
            [k for k in transition_table if k.startswith(opponent_history[-1])],
            key=lambda k: transition_table[k],
            default="RR"
        )[-1]
        return counter_move(prediction)
    strat_funcs = [beat_frequency, beat_last, beat_two_back, markov]
    current_strategy = strat_funcs[strat_index[0]]
    move = current_strategy()
    player_history.append(move)
    guess_counter[move] += 1
    if len(opponent_history) % 100 == 0:
        strat_index[0] = (strat_index[0] + 1) % len(strat_funcs)
    return move