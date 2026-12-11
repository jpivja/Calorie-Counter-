#date will represent a calendar day, and the timedelta will represent a span of days
#these items will be used to store weighin days and do the date math
from datetime import date, timedelta

#the following are the dictionaries for the menu prompts that will prompt users for information 
#activity levels will get the total daily calories a person burns
activity_levels = {
  "1": ("Sedentary (little to no exercise)", 1.2), 
  "2": ("Lightly active (1-3 days/week)", 1.375), 
  "3"; ("Moderatley active (3-5 days/week)", 1.55), 
  "4": ("Very acive (5-6 days/week)", 1.725),
  "5": ("Highly active (6-7 days/week, training)", 1.9),
}

#following dictioinary of dictionary will get the goal for the user and the weekely
# weight change in pounds  
goals = {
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
    expect ValueError:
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
    # for men add 5, for women subtract 161 if men is input then add 5 if women is entered subtract 161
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
  "notes"; notes, , #if there are any warning messages notes will hold them of not it will not print
}

#----------------------Linear Regression--------------------------------------------------------------
#for the following section I used AI to help me build the linear regression for weight prediction as this is my first time encountering any machine learning
#I tried my best to understand what each section was doing as well as tried to trace and comment in my own words what each section did
#I decided to go with a linear regression that would build upon the persons dataset. The user would need to do a couple of weigh ins before the program can predict the weight loss.
#During my research I found the the ideal/best way to when it comes to implementing a predictor of loosing weight is to do a hybrid menaing that 
#the program would use both an input dataset accquired by an outside


