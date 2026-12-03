def weekday(n): 
    weekdays = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    return weekdays[n - 1]

if __name__ == "__main__":
    print(weekday(1))  # Output: Monday
    print(weekday(5))  # Output: Friday
    print(weekday(7))  # Output: Sunday