n = int(input("Enter The Number of players: "))
scores = list(map(int, input("Enter the scores separated by space: ").split()))
unique_scores = list(set(scores))
unique_scores.sort(reverse=True)
runner_up = unique_scores[1]
# Print the runner-up score
print("Runner-up score is:", runner_up)
