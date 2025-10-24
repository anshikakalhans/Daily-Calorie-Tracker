# Project: Daily Calorie Tracker CLI
# Name: Anshika Kalhans
# Date: 24 October 2025
# Description: A console app to track and save daily calorie intake

# Step 1: Welcome Message & Intro
print("Welcome to the Daily Calorie Tracker!")
print("This tool helps you log your meals and track your calorie intake.\n")

# Step 2: Lists to store meal names and calorie values
meals = []
calories = []

# Ask user how many meals they want to enter
n = int(input("How many meals do you want to enter? "))

# Loop to collect meal names and calorie data from user
for i in range(n):
    meal = input(f"Enter meal {i+1} name: ")
    cal = float(input(f"Enter calories for {meal}: "))
    meals.append(meal)
    calories.append(cal)

# Step 3: Perform calorie calculations
total_calories = sum(calories)
average_calories = total_calories / len(calories)

# Ask user for their daily calorie limit
limit = float(input("\nEnter your daily calorie limit: "))

# Step 4: Print total & average calories
print(f"\nTotal Calories Consumed: {total_calories}")
print(f"Average Calories per Meal: {average_calories:.2f}")

# Step 5: Warning system
if total_calories > limit:
    print("⚠️ You have exceeded your daily calorie limit!")
else:
    print("✅ You are within your daily calorie limit.")

# Step 6: Neatly formatted meal summary table
print("\nMeal Summary:")
print("Meal Name\tCalories")
print("-" * 30)

for i in range(len(meals)):
    print(f"{meals[i]}\t\t{calories[i]}")

print("-" * 30)
print(f"Total:\t\t{total_calories}")
print(f"Average:\t{average_calories:.2f}\n")

# Step 7 (Bonus): Save session log to a text file
import datetime
import os

save = input("Do you want to save this session? (yes/no): ").lower()

if save == "yes":
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # Ensure file is created in the same folder as this script
    file_path = os.path.join(os.getcwd(), "calorie_log.txt")
    
    with open(file_path, "a") as file:  # 'a' = append mode
        file.write(f" Calorie Tracker Log - {timestamp}\n\n")
        
        for i in range(len(meals)):
            file.write(f"{meals[i]}: {calories[i]} calories\n")
        
        file.write(f"\nTotal: {total_calories}\n")
        file.write(f"Average: {average_calories:.2f}\n")
        
        if total_calories > limit:
            file.write("Status: Exceeded Limit\n")
        else:
            file.write("Status: Within Limit\n")
        
        file.write("-" * 40 + "\n")
    
    print(f"✅ Report saved to {file_path}")


