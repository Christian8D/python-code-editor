def show_welcome() -> None:
    """Show a quick terminal-style welcome for Unit 4, Fitness Tracker."""
    print(
        r"""
  ________________________________________________
 /                                                \
|   __        __     _                            |
|   \ \      / /__  | | ___ ___  _ __ ___   ___   |
|    \ \ /\ / / _ \ | |/ __/ _ \| '_ ` _ \ / _ \  |
|     \ V  V /  __/ | | (_| (_) | | | | | |  __/  |
|      \_/\_/ \___| |_|\___\___/|_| |_| |_|\___|  |
|                                                 |
|            >>>  TO  UNIT  4  <<<                |
|   ==========================================    |
|   #       Fitness Tracker  |  press Run  #      |
|   ==========================================    |
 \________________________________________________/
"""
    )


show_welcome()

print("=" * 40)
print("         FITNESS TRACKER")
print("              UNIT 4")
print("=" * 40)

# Daily fitness goals
Calories = float(input("Calories goal: "))
Steps = int(input("Steps goal: "))
Minutes = int(input("Exercise minutes goal: "))

Goals = [Calories, Steps, Minutes]
Activities = ["Calories", "Steps", "Exercise minutes"]


def weekly_average(records):
    total = sum(records)
    return total / len(records)


def daily_goal(actual, target):
    if actual >= target:
        return "Goal met"
    else:
        return "Goal not met"


def performance_summary(records, goals, activities):
    summary = ""

    for i in range(len(activities)):
        status = daily_goal(records[i], goals[i])
        summary += f"{activities[i]}: {records[i]} - {status}\n"

    return summary


weeklyData = []

# Record daily progress
for day in range(1, 8):
    print(f"\nDay {day}")

    dailyData = []

    for activity in Activities:
        value = float(input(f"{activity}: "))
        dailyData.append(value)

    weeklyData.append(dailyData)

    print("\nDaily performance:")
    print(performance_summary(dailyData, Goals, Activities))


# Calculate weekly averages
print("\nWeekly averages:")

for i in range(len(Activities)):
    records = []

    for day in weeklyData:
        records.append(day[i])

    average = weekly_average(records)
    print(f"{Activities[i]}: {average:.2f}")
