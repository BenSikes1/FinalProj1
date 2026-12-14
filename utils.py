import matplotlib.pyplot as plt 
import pandas as pd 

def bar_chart(merged_data):
    Basketball_count = 0
    Biked_count = 0
    Frisbee_count = 0
    Hiking_count = 0
    Weights_count = 0
    Intramural_count = 0
    Ran_count = 0
    Walked_count = 0
    Climbing_count = 0


    for x in merged_data["What exercise"]:
        if pd.isna(x):
            continue
        x = x.split(",")
        for i in x:
            i = i.strip()
            if i == "Basketball":
                Basketball_count += 1
            if i == "Biked":
                Biked_count += 1
            if i == "Frisbee":
                Frisbee_count += 1
            if i == "Hiking":
                Hiking_count += 1
            if i == "Weights":
                Weights_count += 1
            if i == "Intramural":
                Intramural_count += 1
            if i == "Ran":
                Ran_count += 1
            if i == "Walked":
                Walked_count += 1
            if i == "Climbing":
                Climbing_count += 1

    Exercise_counts = {"Basketball" : Basketball_count, "Biked" : Biked_count, "Frisbee" : Frisbee_count, "Hiking" : Hiking_count, "Weights" : Weights_count, "intramural" : Intramural_count, "Ran" : Ran_count, "Walked" : Walked_count, "Climbing" : Climbing_count}

    x = Exercise_counts.keys()
    y= Exercise_counts.values()

    plt.figure(layout="constrained")
    plt.bar(x,y, color=["red", "yellow", "blue", "black", "green", "aqua", "purple", "olive", "pink"])
    plt.xticks(fontsize=8)
    plt.title("Counts of Unique Exercises")
    plt.show

def pie_chart(merged_data):
    grouped_by_day = merged_data.groupby("Day of Week")

    mean_exercise_per_day = grouped_by_day["Hrs of exercise"].mean()

    labels = mean_exercise_per_day.index
    values = mean_exercise_per_day.values
    colors = ["aqua", "Green", "Orange", "Red", "Yellow", "Purple", "Pink"]

    plt.figure(layout = "constrained")
    plt.pie(values, labels=labels, colors = colors, autopct="%1.1f%%")
    plt.title("Distribution of Hours of Exercise")
    plt.show