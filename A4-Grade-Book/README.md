A4 - Student Gradebook Lookup

What This Program Does

This Python program manages student grades through a dictionary. Users can look up a student's grades, find their average, highest score, scores above average, and arrange grades in descending order. If a student can't be found in the dictionary, the program asks the user if they want to enter the new student information into the gradebook.

How to Run

Python must be installed.

Open the file in VS code.

Run the program.

Enter a student name when asked.

Screenshot

![A4 program running](A4-Screenshot.png)

Career Map Discussion

An upsert is when a database checks if a record is already there, and if it is, it gets updated, and if not, a new one gets created. Databases use it because doing both in one step is easier and helps avoid duplicate records. My gradebook program does part of this since it looks up a student first before asking the user to add a new one. In the real world, an online store does this when it checks if your email already has an account before asking you to create a new one.
