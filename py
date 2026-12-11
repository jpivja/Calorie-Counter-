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

#following dictionary of dictionaries will get the goal for the user and the weekely weight change in pounds
goals = {
  
}
