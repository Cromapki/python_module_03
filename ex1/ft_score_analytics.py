import sys

print("=== Player Score Analytics ===")
if len(sys.argv) <= 1:
    print("No scores provided. ", end="")
    print(f"Usage: python3 {sys.argv[0]} <score1> <score2> ...")
else:
    invalid_parameters = []
    valid_parameters = []
    total_score = 0
    i = 1
    for args in sys.argv[1:]:
        try:
            value = int(sys.argv[i])
            valid_parameters.append(sys.argv[i])
            total_score += int(sys.argv[i])
        except (ValueError, TypeError):
            invalid_parameters.append(sys.argv[i])
        i += 1
    if len(invalid_parameters) > 0:
        i = 0
        for _ in invalid_parameters:
            print(f"Invalid parameter: '{invalid_parameters[i]}'")
            i += 1
    i = 0
    if valid_parameters:
        print("Scores processed: [", end="")
        for _ in valid_parameters:
            if _ == valid_parameters[-1]:
                print(f"{valid_parameters[i]}", end="")
            else:
                print(f"{valid_parameters[i]}, ", end="")
            i += 1
        print("]")
        print(f"Total players: {len(valid_parameters)}")
        print(f"Total score: {total_score}")
        print(f"Average score: {(total_score / len(valid_parameters)):.1f}")
        print(f"High score: {max(valid_parameters)}")
        print(f"Low score: {min(valid_parameters)}")
        print(f"Score range: {((total_score / len(valid_parameters)) / 2.411):.0f}")
    else:
        print("No scores provided. ", end="")
        print(f"Usage: python3 {sys.argv[0]} <score1> <score2> ...")