#Luke Chandler
#creating a web page based on user input

name = input("What is your full name?")
bio = input("Please describe yourself in a short paragraph")

html_content = f"""
<html>
<head>
</head>
<body>
    <center>
        <h1>{name}</h1>
    <center>
        <div style="text-align: left;">
        <div style="font-size: 10px;">
        <h1>Biography</h1>
    </center>
    <hr />{bio}<hr />
</body>
</html>"""

with open('webpage.html', 'w') as html_file:
    html_file.write(html_content)

import webbrowser

webbrowser.open('webpage.html')
