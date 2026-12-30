def get_average(scores):
    average = sum(scores) / len(scores)
    return average

def get_result(average):
    if average >= 10:
        return "Pass"
    else:
        return "Fail"

def get_best_and_worst(scores):
    best = max(scores)
    worst = min(scores)
    return best, worst

my_scores = [18, 19.5, 16, 20]
my_average = get_average(my_scores)
result = get_result(my_average)
best_score, worst_score = get_best_and_worst(my_scores)

print(f"Average: {my_average:.2f}")
print(f"Result: {result}")
print(f"Best score: {best_score}")
print(f"Worst score: {worst_score}")