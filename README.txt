STUDENT EXAM REGISTRATION - BURP SUITE PRACTICE LAB
=====================================================

SETUP
-----
1. Install Python 3 (https://python.org)
2. Open terminal in this folder and run:

   pip install flask
   python app.py

3. Open browser: http://localhost:5000

BURP SUITE SETUP
----------------
1. Open Burp Suite
2. Proxy > Options > listener on 127.0.0.1:8080
3. Set browser proxy to 127.0.0.1:8080
4. Turn Intercept ON
5. Submit the form — Burp will catch the POST request

WHAT TO PRACTICE
----------------
Repeater:  Right-click request > Send to Repeater
           Change field values (age, marks, roll_no) and resend

Intruder:  Right-click request > Send to Intruder
           Mark §roll_no§ as payload position
           Payload type: Numbers (1000 to 9999)
           Start attack, sort by response length
