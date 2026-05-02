# Course information dictionary
from selectors import SelectSelector

room_numbers = {"CSC101" : "3004", "CSC102" : "4501", "CSC103" : "6755", "NET110" : "1244", "COM241": "1411"}
instructors = {"CSC101" : "Haynes", "CSC102" : "Alvarado", "CSC103" : "Rich", "NET110" : "Burke", "COM241" : "Lee"}
meeting_times = {"CSC101" : "8:00 am", "CSC102" : "9:00 am", "CSC103" : "10:00 am", "NET110" : "11:00 am", "COM241" : "1:00 pm"}

#User input
course_number = input("Enter course number: ").upper()

#Display course information
if course_number in room_numbers:
 print("\nCourse Information")
 print("------------------")
 print("Room Number:", room_numbers[course_number])
 print("Instructor:", instructors[course_number])
 print("Meeting Time:", meeting_times[course_number])
else:
 print("Error: Course Not Found")



