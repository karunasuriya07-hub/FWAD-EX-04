## EX-04 Slot Time Table using CSS and HTML

# AIM

To write a html webpage page to display your slot timetable.

# ALGORITHM

STEP 1
Create a Django-admin Interface.

STEP 2
Create an App inside the Django project.

STEP 2
Create a static folder uder the created App and insert HTML code.

STEP 3
Create a simple table using <table> tag in html with the relevant attributes.

STEP 4
Add rows using table row tag.

STEP 5
Add your course schedule using table tag.

STEP 6
Execute the program using runserver command.

# PROGRAM
'''

index.html
'''
<!DOCTYPE html>
<html>
    <head>
        Timetable
    </head>
    <body>
        <h1 align="center"> SLOT TIMETABLE </h1>
        <table border="1" align="center" bgcolor="lightgreen" width="80%">
        <tr bgcolor="lightgray">
            <td>Day</td>
            <td>9.00-9.30</td>
            <td>9.45-11.15</td>
            <td>11.15-1.15</td>
            <td>1.15-2.45</td>
            <td>3.00-4.30</td>
        </tr>
        <tr>
            <td>Monday</td>
            <td>Software Engineering</td>
            <td>Software Engineering</td>
            <td>Lunch Break</td>
            <td> </td>
            <td>Matrics and calculus</td>
        </tr>
        <tr>
            <td>Tuesday</td>
            <td>Web Development</td>
            <td>Python</td>
            <td>Lunch Break</td>
            <td>Matrix and Calculus</td>
            <td> </td>
        </tr>
        <tr>
            <td>Wednesday</td>
            <td></td>
            <td> </td>
            <td>Lunch Break</td>
            <td> </td>
            <td> </td>
        </tr>
        <tr>
            <td>Thursday</td>
            <td>Communicative English</td>
            <td>Python</td>
            <td>Lunch Break</td>
            <td> Web Development</td>
            <td> </td>
        </tr>
        <tr>
            <td>Friday</td>
            <td>Communicative English</td>
            <td> </td>
            <td>Lunch Break</td>
            <td> </td>
            <td>Web Development</td>
        </tr>
        <tr>
            <td>Saturday</td>
            <td>Python</td>
            <td></td>
            <td>Lunch Break</td>    
            <td>BEEE</td>
            <td> </td>
        </tr>
    </table>
    </body>
</html>
'''

urls.py

from django.contrib import admin
from django.urls import path
from timetable import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
]

view.py

from django.shortcuts import render
from django.conf import settings
from django.http import HttpResponse
from pathlib import Path

def home(request):
    file_path = Path(settings.BASE_DIR) / 'timetable' / 'static' / 'index.html'
    return HttpResponse(file_path.read_text(encoding='utf-8'))

'''

# OUTPUT
![alt text](<FWAD EXP-4 OUTPUT-1.png>)
![alt text](<FWAD EXP-4 OUTPUT-2.png>)

# RESULT

The program for creating slot timetable using basic HTML tags is executed successfully.


