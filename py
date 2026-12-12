#date will represent a calendar day, and the timedelta will represent a span of days
#these items will be used to store weighin days and do the date math
from datetime import date, timedelta

#the following are the dictionaries for the menu prompts that will prompt users for information 
#activity levels will get the total daily calories a person burns
ACITIVITY_LEVELS = {
  "1": ("Sedentary (little to no exercise)", 1.2), 
  "2": ("Lightly active (1-3 days/week)", 1.375), 
  "3": ("Moderatley active (3-5 days/week)", 1.55), 
  "4": ("Very acive (5-6 days/week)", 1.725),
  "5": ("Highly active (6-7 days/week, training)", 1.9),
}

#following dictioinary of dictionary will get the goal for the user and the weekely
# weight change in pounds  
GOALS = {
    "1": {"name": "Lose weight (slow, 0.5 lb/wk)", "lb_per_week": -0.5},
    "2": {"name": "Lose weight (moderate, 1 lb/wk)", "lb_per_week": -1.0},
    "3": {"name": "Lose weight (fast, 1.5 lb/wk)", "lb_per_week": -1.5},
    "4": {"name": "Maintain weight", "lb_per_week": 0.0},
    "5": {"name": "Gain weight (lean, 0.5 lb/wk)", "lb_per_week": 0.5},
    "6": {"name": "Gain weight (moderate, 1 lb/wk)", "lb_per_week": 1.0},
}

#needed for mathimatical calculations later on 
#one pound of body weight is about 3500 calories
KCAL_PER_LB = 3500

#following dictionary will define the minimum calories for men and females
MIN_CALORIES = {"men":1500, "female": 1200}

#variables will help with the conversion between KG and LBS as well as CM and INCHES
KG_PER_LB = 0.453592
CM_PER_INCH = 2.54

#following function will keep askign user to enter a valid input, there will be a loop until the proper information is entered
def ask_float(prompt, low, high):
  #while statement will loop until a valid input is entered
  while True:
    #will try and catch if there is an error it will print error message
    try:
      #will convert a text to a decimal number
      value = float(input(prompt))
      #will verify that the value is within the allowed range
      if low <= value <= high:
        #will exit the function with the value 
        return value
      print(f"Please value a value between {low} and {high}. ")
    except ValueError:
    #an error will print if user does not enter a valid input
      print(" That's not a number, please try again.")

#following function will ensure that the user enter a valid choice when prompted
def ask_choice(prompt, valid_options):
  #while statement will loop until a valid input is entered
  while True:
    #.strip() will remove extra spaces and .loop() will make the input case insensitive
    choice = input(prompt).strip().lower()
    #if will amek sure that the amswer is a valid option choosen by the user
    if choice in valid_options:
      return choice
    #will print the following message if it is not valid
    print(f" Please choose one of: {', '.join(valid_options)}")


#function that will start the calorie intake using BMR
#need to convert from lbs to kg and inches to cm
#different values from men to female
def calculate_bmr(weight_lb, height_in, age, sex):
    """
    BMR = Basal Metabolic Rate: calories your body burns at complete rest.
    will use the Mifflin-St Jeor equation to convert lb/in to kg/cm internally
    """
    weight_kg = weight_lb * KG_PER_LB
    height_cm = height_in * CM_PER_INCH
    # formula shared by both sexes
    base = 10 * weight_kg + 6.25 * height_cm - 5 * age
    # for male add 5, for women subtract 161 if men is input then add 5 if women is entered subtract 161
    return base + 5 if sex == "male" else base - 161

#calculting the the calories
def calculate_targets(profile):
    
    # following will calculate and return a library of the calories burned at rest with input information from user
    bmr = calculate_bmr(profile["weight_lb"], profile["height_in"],
                        profile["age"], profile["sex"])
    # TDEE = Total Daily Energy Expenditure BMR scaled by activity level choosen above
    tdee = bmr * profile["activity_factor"]

    # following will calculate how many calories per day to add/remove to hit the weekly goal.
    daily_adjustment = profile["lb_per_week"] * KCAL_PER_LB / 7
    target = tdee + daily_adjustment

    # need to place a safety check - to never go below the minimum for the user's sex what a user needs to survive 
    floor = MIN_CALORIES[profile["sex"]]
    notes = []  
    if target < floor:
        notes.append(f"Target raised to the safe minimum of {floor} kcal/day.")
        target = floor

#dictionary will get all the calculated numbers and combine it into one object so that it can return multiple values at once
    return {
  "bmr": round(bmr),#variable for the calories burned at rest
  "tdee": round(tdee),#variable for calories burned eaech day during activity
  "target": round(target),#variable for the final daily calorie goal
  "daily_adjustment": round(daily_arguement),#the calories that will be added or removed for the goal
  "notes": notes,  #if there are any warning messages notes will hold them of not it will not print
}

#----------------------Linear Regression--------------------------------------------------------------
#For the following section I used AI to help me build the linear regression for weight prediction as this is my first time encountering any machine learning
#I tried my best to understand what each section was doing as well as tried to trace and comment in my own words what each section did
#I decided to go with a linear regression that would build upon the persons dataset. The user would need to do a couple of weigh ins before the program can predict the weight loss.
#During my research I found that the ideal/best way to when it comes to implementing a predictor of loosing weight is to do a hybrid meaning that 
#the program would use both an input dataset accquired by an outside source and use weighin dataset from the user to better predict their accuracy of losing weight

def linear_regression(xs, ys): #will return the slope intercept and r_squared()
    #y = slope * x + intercept.
    #the xs will be a list of days since the first weigh in and the ys will be the list of weights 
    #will find the mean using lambda of the sum of values and the number of values there are 
    mean = lambda values: sum(values) / len(values)
    mean_x = mean(xs)  # average of the x values
    mean_y = mean(ys)  # average of the y values

    #following section will ensure that there is data from different days to avou=id that there is no division by 0
    ss_xx = sum((x - mean_x) ** 2 for x in xs)#will verify how spread out the data is and add 
    # zip() pairs up each x with its matching y.
    ss_xy = sum((x - mean_x) * (y - mean_y) for x, y in zip(xs, ys))
    if ss_xx == 0:
        #will raise an error if there is no weigh-ins on different days to ensure there is not divsion by 0
        raise ValueError("Need weigh-ins on at least two different days.")

    slope = ss_xy / ss_xx                 # slope will be the pounds gained/lost per day
    intercept = mean_y - slope * mean_x   # the predicted weight at day 0

    # R-squared measures the line of best fit for the data (1.0 = perfect fit).
    ss_tot = sum((y - mean_y) ** 2 for y in ys)  # total variation in weights total sum of squares is the baseline
    ss_res = sum((y - (slope * x + intercept)) ** 2 #resedial sum of squares which will account for left over errors
                 for x, y in zip(xs, ys))        #variation the line can't explain
    r_squared = 1 - ss_res / ss_tot if ss_tot != 0 else 1.0#this is for the fraction of error leftover after drawing the trendline
    return slope, intercept, r_squared#return the slope intercept and the r_squared

#the function will print the progress of the profile and logs 
def predict_progress(profile, log):
    """Fit the regression to the weigh-in log and print predictions."""
    #if statement will make sure that there are two logs else it will print a warning message 
    if len(log) < 2:
        print("\nNeed at least 2 weigh-ins (on different days) to predict. "
              "Log more weights first.")
        return

    #following section will turn the dates entered into numbers x will be the days sicen the first weigh-in
    start_day = log[0]["date"]
    xs = [(entry["date"] - start_day).days for entry in log]  # list comprehension

    #following will use map() to call lambda on every entry in log to collect the result and then it will be created into a list 
    ys = list(map(lambda e: e["weight_lb"], log))             # list of weights

    # try statement will run the regression and catch the error if all dates are identical
    try:
        slope, intercept, r2 = linear_regression(xs, ys)
    except ValueError as err:
        print(f"\n{err}")
        return
    
    #will print the results of the regression with teh weighins, the trend and the fit
    print("\n=== Regression Results ===")
    print(f"Weigh-ins used     : {len(log)}")
    print(f"Trend              : {slope * 7:+.2f} lb per week")  # daily slope * 7
    print(f"Fit quality (R^2)  : {r2:.3f}")

    #following will predict the weights in the future by plugging future day numbers into the line
    last_x = xs[-1]  # the number of days of the most recent weigh-in
    print("\nPredicted weight:")
    for days_ahead in (7, 14, 30, 60, 90):  # tuple of look-ahead periods
        predicted = slope * (last_x + days_ahead) + intercept  # y = mx + b
        when = start_day + timedelta(days=last_x + days_ahead)  # calendar date
        print(f"  In {days_ahead:>2} days ({when}): {predicted:.1f} lb")

    # estimated day of when the goal weight will be reached
    goal = profile.get("goal_weight_lb")  # .get() returns None if the key is missing
    if goal is None:
        return  # "maintain" users will have no goal weight do funtion will return no value 
    current_fit = slope * last_x + intercept  # where the trend line says user will be at 
    needed = goal - current_fit               # pounds still left to go to reach goal 
    print(f"\nGoal weight        : {goal:.1f} lb")

    if abs(needed) < 0.2:#will verify if the goal has been reached
        print("You're at your goal weight!")
    elif slope == 0 or (needed > 0) != (slope > 0):
        #if goal weight not reached will provide needed change and trend point in opposite directions or trend is flat
        print("Your current trend is moving away from (or not toward) your goal.")
        print("Consider adjusting your calories or checking your logging.")
    else:
        #  will calculate the days = pounds to go / pounds per day
        days_needed = needed / slope
        eta = start_day + timedelta(days=last_x + days_needed)#will porject the time to reach the desired weight
        print(f"Estimated arrival  : {eta} (~{days_needed:.0f} days from last weigh-in)")

    #will compare the planned rate with the actual rate of the user
    #will function as a progress check for the user
    planned = profile["lb_per_week"]
    actual = slope * 7
    if planned != 0:
        print(f"\nPlan vs. reality   : planned {planned:+.2f} lb/wk, "
              f"actual {actual:+.2f} lb/wk")
        if abs(actual - planned) <= 0.35:  # if the user is within 0.35 lb/week they are on track 
            print("You're right on track. Keep it up!")
        else:#if they are not witin 0.35 lb/week then they will be notified
            print("You're off plan. Review your intake and activity.")


#following function will print the calorie plan for the target goal and the macronutirent breakdown for the individual
def print_targets(profile, results):
    print("\n=== Your Calorie Plan ===")
    print(f"Goal               : {profile['goal_name']}")
    print(f"BMR                : {results['bmr']} kcal/day (calories at rest)")
    print(f"Maintenance (TDEE) : {results['tdee']} kcal/day")
    print(f"Daily adjustment   : {results['daily_adjustment']:+d} kcal")  # + / - sign for surplus or defiect
    print(f"TARGET             : {results['target']} kcal/day")
    # print any warnings collected earlier if they are any
    for note in results["notes"]: 
        print(f"  * {note}")

    #dictionary macros will divide the nutrients between protein carbs and fat and return each as a tuple 
    macros = {"Protein": (0.30, 4), "Carbs": (0.40, 4), "Fat": (0.30, 9)}

    #following lambda function will convert the daily calories into grams of food
    to_grams = lambda share, kcal_per_g: results["target"] * share / kcal_per_g

    print("\nSuggested macros:")
    #for loop will go through the macros and to_grams dictionaries and will print the results
    for name, (share, kcal_per_g) in macros.items():  # will unpack key and tuple together
        # :<8 will left-aligns the name in 8 spaces for easier readability
        print(f"  {name:<8}: {to_grams(share, kcal_per_g):.0f} g")
      
#following function will hold the profile for the user 
def setup_profile():
    print("\n--- Profile Setup ---")
    #here it will ask user for input and return the profile as a dictionary
    sex = ask_choice("Sex (for BMR formula) [male/female]: ", ["male", "female"])
    age = ask_float("Age (years): ", 15, 100) #the range user is able to enter 
    weight_lb = ask_float("Current weight (lb): ", 66, 660)#the range user is able to enter
    height_in = ask_float("Height (inches): ", 48, 90)#height allowed to be entered
  #the activity menu will be continuously displayed to users by looping over the activity levels dictionary
    print("\nActivity level:")
    for key, (label, _) in ACTIVITY_LEVELS.items():  # the '_' will ignore the multiplier here
        print(f"  {key}. {label}")
        #will use ask choice to ensure that the acivitys are within range
    activity = ask_choice("Choose 1-5: ", list(ACTIVITY_LEVELS)) 
  #the goal menu will be printed with the following for loop 
    print("\nWeight goal:")
    for key, info in GOALS.items():
        print(f"  {key}. {info['name']}")
    goal_key = ask_choice("Choose 1-6: ", list(GOALS))
    goal = GOALS[goal_key]  # will look at the chosen goal's dictionary


#goal weight will hold a constant None value if  goal weight is to mantair
    goal_weight_lb = None  
    #otherwise if goal weight is not 0 then word lose will be user wnats a < 0 and gain will mean > 0 
    if goal["lb_per_week"] != 0:
        word = "lose" if goal["lb_per_week"] < 0 else "gain"
        #here program will make sure that the goal weight is a float value between 66 and 600
        goal_weight_lb = ask_float(f"Goal weight to {word} to (lb): ", 66, 660)
        # program will make sure that the goal weight is less than current weight if goal is to loose weight
        # will make print an error message if the goal weight does not match the proper weight
        if (goal["lb_per_week"] < 0) != (goal_weight_lb < weight_lb):
            print("  Warning: goal weight doesn't match your chosen direction.")

    
    #following return statement will create a dictionary of the values entered by the user 
    #and they will be pass it through calculate_targets and predict_progress functions 
    return {
        "sex": sex, "age": age,
        "weight_lb": weight_lb, "height_in": height_in,
        "activity_factor": ACTIVITY_LEVELS[activity][1],  # [1] = the multiplier
        "goal_name": goal["name"], "lb_per_week": goal["lb_per_week"],
        "goal_weight_lb": goal_weight_lb,
    }

#following function will be used to gather weight logged by the user with the date it was logged
def log_weight(log):
    print("\n--- Log a Weigh-In ---")#header displayed for the user to see
    raw = input("Date (YYYY-MM-DD, blank for today): ").strip()#strip will remove the spaces from the input entered
    try:
        # statemtent will convert text like "2026-12-07" into a date object and if left empty it wil use todays date as the date
        entry_date = date.fromisoformat(raw) if raw else date.today()
    #if an improper date is entered then the user will receive an errora message
    except ValueError:
        print("Invalid date format.")
        return

    #will make sure that the weigh_lb is a floating point value witin range
    weight_lb = ask_float("Weight (lb): ", 66, 660)
    #the log will be a list of dictionaries of the weighins that were entered by user 
    #each new entry will be added to the ongoing log list
    log.append({"date": entry_date, "weight_lb": weight_lb})

    #here the lambda will help sort the dates from oldest to newest rather than the list being sorted by weight
    log.sort(key=lambda e: e["date"])
    print(f"Logged {weight_lb:.1f} lb on {entry_date}.")

#following function will print the weighins entered by the user 
def show_log(log):
    print("\n--- Weigh-In History ---")
    #if there is no history of weighins then the user will receive a message 
    #letting them know no entries entered
    if not log:  
        print("No entries yet.")
        return
    #for loop will print the date and the lbs entered for the weighin history
    for entry in log:
        print(f"  {entry['date']}  {entry['weight_lb']:.1f} lb")

#the following function will print a summary of the weigh-ins that have been entered witin the last 30 days 
def show_summary(log):
    print("\n--- Weigh-In Summary ---")#header for the summary 
    #if there is no log user will see that there are no entires to display
    if not log:
        print("No entries yet.")
        return

    
    #user will be able to see the heaviest weight they have enrtered and the lightest weight 
    #heaviest will collect the entry with the largest weight from the dictionary and the lighest will collect the smallest weight
    #result will be the whole dictinary so that user is able to see the date of the weigh-in 
    heaviest = max(log, key=lambda e: e["weight_lb"])
    lightest = min(log, key=lambda e: e["weight_lb"])
    print(f"Heaviest : {heaviest['weight_lb']:.1f} lb on {heaviest['date']}")
    print(f"Lightest : {lightest['weight_lb']:.1f} lb on {lightest['date']}")

    #here the log is sorted by weight so user will be abel to see the change from the first weigh in to the most recent log 
    #log[0] will grab the oldest weighin while log[-1] the latest one and they will be subracted to see the difference in change from the beginning to ending
    #print will show the overchange over the amount of weigh-ins
    change = log[-1]["weight_lb"] - log[0]["weight_lb"]
    print(f"Overall change: {change:+.1f} lb across {len(log)} weigh-ins")

    
    #the cutoff will allow to display information only from within 30 days anything else will be excluded
    #date.today will get the date from datetime module which will be the day of and timedelta will get the duration of 30 days
    #subrracting both values will result in the 30 day cutoff which will then print the weigh ins 
    cutoff = date.today() - timedelta(days=30)
    recent = list(filter(lambda e: e["date"] >= cutoff, log))
    print(f"\nLast 30 days ({len(recent)} weigh-ins):")
    if not recent:
        print("  None in this period.")
    for entry in recent:
        print(f"  {entry['date']}  {entry['weight_lb']:.1f} lb")

#reset function will allow for modification of objects instread of creating new ones 
#this will allow to for the functions to point to the new data that is being entered rather than looking at outdated information
#this will help to swap out the contianers infomration so that the addresses stay the same 
def reset_profile(profile, log):
    
    new_profile = setup_profile()
    profile.clear()#clears the profile
    profile.update(new_profile) #will update with new prfile information 
    log.clear()
    #this will start a new start a new weigh-in and date for for it
    log.append({"date": date.today(), "weight_lb": profile["weight_lb"]})
    print_targets(profile, calculate_targets(profile))

#this function will load demo data for the profile and log for the linear regression 
#there will be 8 weeks of realistic weighins to allow for testing, there will be small ups and downs like daily fluctutaions 
def load_demo_data(profile, log):
    #the following are ups and downs for a day-to-day weight fluctiation
    noise = [0.0, 0.6, -0.4, 0.2, -0.6, 0.4, 0.0, -0.2]
    #to account for days when a person does not hit the goal there were will be a 85% rate that a person reaches the goal daily
    weekly_change = profile["lb_per_week"] * 0.85
    #demo starts 8 weeks ago to make sure that the weighin has a similar day to today 
    start = date.today() - timedelta(days=7 * len(noise))
    log.clear()  # will remove existing entries
    # enumerate() will give both the week number and the matching noise value
    for week, jitter in enumerate(noise):
        #this dictionary is built for the 8 week demo the date will be calcualted with a start date and the number of week nultiplied by 7 days/week
        #the weight_lb is the starting weight with a weekly change and the predefiend weeks noise
        log.append({
            "date": start + timedelta(days=7 * week),
            "weight_lb": profile["weight_lb"] + weekly_change * week + jitter,
        })
    print(f"Loaded {len(log)} demo weigh-ins.")#will print the loaded demo weighins 

#main function will initialize the program and gather information 
def main():
    #the header for the program will be printed 
    print("=" * 50)  # will print a line of 50 '=' characters
    print("  CALORIE CALCULATOR & WEIGHT PREDICTOR")
    print("=" * 50)

    profile = setup_profile()#will setup the profile

    #following is a list of dictionaries for the weight entered by user and the date entered
    #later weighins will be appended to the list with either the log_weight() or load_demo_data()
    log = [{"date": date.today(), "weight_lb": profile["weight_lb"]}]
    print_targets(profile, calculate_targets(profile))
   
    
    #the menu dictionary will display the menu for the user and it will use lambda function in order to perform the actions from the functions defined
    menu = {
        "1": ("Recalculate calorie plan / change profile",#will ask the profile questions again and add the information to the profile
              lambda: reset_profile(profile, log)),
        "2": ("Log a weigh-in", lambda: log_weight(log)),#will log the weight entered by the user
        "3": ("View weigh-in history", lambda: show_log(log)),#will allow users to see the weighin log ins 
        "4": ("Predict future weight (linear regression)",#will predecit the weight depending on user goals (maintain, loose, or gain weight) using the linear regression 
              lambda: predict_progress(profile, log)),
        "5": ("Load demo data (for testing the prediction)",#will load a demo for users 
              lambda: load_demo_data(profile, log)),
        "6": ("Weigh-in summary (heaviest, lightest, last 30 days)",#will allow users to see the history over the last 30 days 
              lambda: show_summary(log)),
        "7": ("Quit", None),#will allow users to exit the program
    }
    #while statement will loop menu until user quits the program
    while True:  
        print("\n--- Menu ---")
        for key, (label, _) in menu.items():  # '_' will ignore the lambda when printing
            print(f"  {key}. {label}")
        choice = ask_choice("Choose: ", list(menu))#will prompt have user enter a choice from the menu
        
        #if user enters the value 7 then the program will exit 
        if choice == "7":
            print("Goodbye, you got this!")
            break  # will exit the while loop, ending the program
        
        menu[choice][1]()#will call menu and execute lambda from the same container swapping out the information


#this will make main run only when it is executed directly 
#will only allow the helper functions to be loaded if it is ran elsewhere
#implemented for python best practice
if __name__ == "__main__":
  main()




  

























