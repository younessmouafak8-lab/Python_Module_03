import sys


def main() -> None:
    print("=== Player Score Analytics ===")
    if len(sys.argv) == 1:
        print("No scores provided. Usage: "
              "python3 ft_score_analytics.py <score1> <score2> ...\n")

    else:
        try:
            players = len(sys.argv) - 1
            total = 0
            scores = []
            for score in sys.argv[1:]:
                score = int(score)
                scores += [score]
                total += score
        except ValueError as e:
            print("Value Error:", e)
            return
        except Exception as e:
            print("An Error occured:", e)
        average = total / players
        max_score = max(scores)
        min_score = min(scores)
        print("Scores processed:", scores)
        print("Total players:", players)
        print("Total score:", total)
        print("Average score:", average)
        print("High score:", max_score)
        print("Low score:", min_score)
        print("Score range:", max_score - min_score)
        print()


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print("Error :(", e)
