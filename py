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
    
    # follwoing will calculate and return a library of the calories burned at rest with input information from user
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
