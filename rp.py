"""
ROCK - PAPER - SCISSORS AI
---------------------------
A simple "AI" that tries to guess your next move by studying
the choices you've made so far. It's not magic - it's just
counting patterns! This is actually how a lot of real AI works:
look at past data, find the most common pattern, predict the future.

How the "AI" thinks:
1. It remembers every move you've played.
2. It looks at what you played AFTER your last move, historically.
3. It guesses you'll do that again, and picks the move that beats it.
4. The more you play, the smarter it gets!
"""

import random

CHOICES = ["rock", "paper", "scissors"]

# This beats what, in Rock-Paper-Scissors
BEATS = {
    "rock": "paper",       # paper beats rock
    "paper": "scissors",   # scissors beats paper
    "scissors": "rock"     # rock beats scissors
}

# This dictionary is the AI's "memory".
# It stores: after playing X, what did the player play next?
# Example: {"rock": {"rock": 2, "paper": 5, "scissors": 1}}
# means after playing rock, the player played paper 5 times.
memory = {
    "rock": {"rock": 0, "paper": 0, "scissors": 0},
    "paper": {"rock": 0, "paper": 0, "scissors": 0},
    "scissors": {"rock": 0, "paper": 0, "scissors": 0},
}

last_player_move = None  # what the player played last round


def ai_predicts_and_picks():
    """The AI guesses your next move and picks a move to beat it."""
    global last_player_move

    if last_player_move is None:
        # First round - the AI has no data yet, so it just guesses randomly
        return random.choice(CHOICES)

    # Look at the memory for what usually happens after the player's last move
    options = memory[last_player_move]

    # Find the move the player has picked most often after this move
    predicted_move = max(options, key=options.get)

    # If the AI has no useful data yet (all zeros), just guess randomly
    if options[predicted_move] == 0:
        return random.choice(CHOICES)

    # Pick the move that beats the predicted move
    counter_move = BEATS[predicted_move]
    return counter_move


def decide_winner(player, ai):
    if player == ai:
        return "tie"
    elif BEATS[player] == ai:
        return "ai"       # the AI's move beats the player's move
    else:
        return "player"   # the player's move beats the AI's move


def main():
    global last_player_move

    print("=" * 40)
    print("  ROCK - PAPER - SCISSORS vs AI")
    print("=" * 40)
    print("Type 'rock', 'paper', 'scissors', or 'quit' to stop.\n")

    player_score = 0
    ai_score = 0
    rounds_played = 0

    while True:
        player_move = input("Your move: ").strip().lower()

        if player_move == "quit":
            break

        if player_move not in CHOICES:
            print("Please type rock, paper, scissors, or quit.\n")
            continue

        ai_move = ai_predicts_and_picks()
        result = decide_winner(player_move, ai_move)

        print(f"AI played: {ai_move}")

        if result == "tie":
            print("It's a tie!\n")
        elif result == "player":
            print("You win this round!\n")
            player_score += 1
        else:
            print("AI wins this round!\n")
            ai_score += 1

        # Now teach the AI: update its memory with what just happened
        if last_player_move is not None:
            memory[last_player_move][player_move] += 1

        last_player_move = player_move
        rounds_played += 1

    print("\n" + "=" * 40)
    print(f"Final Score after {rounds_played} rounds:")
    print(f"  You: {player_score}   AI: {ai_score}")
    if ai_score > player_score:
        print("The AI learned your patterns and won! Try to be less predictable next time.")
    elif player_score > ai_score:
        print("You beat the AI! Nicely done.")
    else:
        print("It's a tie overall!")
    print("=" * 40)


if __name__ == "__main__":
    main()
