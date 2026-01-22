from pyscript import document, display

# Club data
club_info = {"science" : { # science club
    'Club': 'Science Club',
    'Description': 'A club for students who are interested in the field of science and want to explore various scientific concepts.',
    'Meeting Time': 'Fridays at 2pm-4pm',
    'Location': 'Room 404',
    'Club Moderator': 'Ms. Jameeelyn Maramag',
    'Number of Members': 18
},
"math" : { # math club
    'Club': 'Math Club',
    'Description': 'A club for students who are interested in mathematics and problem solving.',
    'Meeting Time': 'Mondays at 2:30pm to 4:30pm',
    'Location': 'Room 404',
    'Club Moderator': 'Mr. Nichol Gabuya',
    'Number of Members': 16
},

"ss" : { # social studies club
    'Club': 'Social Studies Club',
    'Description': 'A club for students who are interested in history, geography and social sciences.',
    'Meeting Time': 'Tuesdays and Thursdays at 3pm to 4pm',
    'Location': 'Room 410',
    'Club Moderator': 'Mr. Robert Lim',
    'Number of Members': 21
},

"cocc" : { # cadet officer candidate course
    'Club': 'Cadet Officer Candidate Course',
    'Description': 'A course/club focused on leadership and basic cadet training.',
    'Meeting Time': 'Wednesdays at 2:30pm to 4:30pm',
    'Location': 'Quadrangle/Theatro Preciosa/4th Floor',
    'Club Moderator': 'SSgt Jemima David, PA (Res)',
    'Number of Members': 24
},

"glee" : { # glee club
    'Club': 'Glee Club',
    'Description': 'A choir/performing club for students who enjoy singing.',
    'Meeting Time': 'Mondays and Fridays at 3pm to 4pm',
    'Location': 'HS Music Room',
    'Club Moderator': 'Mr. Denver Martin',
    'Number of Members': 28
},

"dance" : { # dance club
    'Club': 'Dance Club',
    'Description': 'A club for students who enjoy dance and choreography.',
    'Meeting Time': 'Tuesdays at 3pm to 5pm',
    'Location': 'Theatro Preciosa',
    'Club Moderator': 'Mr. Alfred Cases',
    'Number of Members': 'N/A'
},

"clubs_map" : { # mapping for select options
    'science': 'science',
    'math': 'math',
    'ss': 'ss',
    'cocc': 'cocc',
    'glee': 'glee',
    'dance': 'dance',
}}

def show_club_information (e): # event handler
    select_club = document.getElementById('club_select').value
    if select_club == "ict":
        document.getElementById('club_info').innerHTML = "Please select a club first."
        return
    info = club_info[select_club]
    info_html = f"""
    <h4>{info['Club']}</h4>
    <p><strong>Description:</strong> {info['Description']}</p>
    <p><strong>Moderator:</strong> {info['Club Moderator']}</p>
    <p><strong>Meeting Dates:</strong> {info['Meeting Time']}</p>
    <p><strong>Location:</strong> {info['Location']}</p>
    <p><strong>Number of Members:</strong> {info['Number of Members']}</p>
    """
    document.getElementById('club_info').innerHTML = info_html