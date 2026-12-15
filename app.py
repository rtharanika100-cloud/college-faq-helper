
from flask import Flask

app = Flask(__name__)


# 1. Home Route
@app.route("/")
def home():
    return """
    <h1>Welcome to College FAQ Helper</h1>
    <p>Your one-stop solution for college information.</p>
    <p>Find information about courses, exams, admissions and more.</p>
    """


# 2. About Route
@app.route("/about")
def about():
    return """
    <h1>About Us</h1>
    <p>This is a simple FAQ helper for college students.</p>
    <p>It is built by Tharanika, a computer science student.</p>
    """


# 3. FAQ Route
@app.route("/faq")
def faq():
    return """
    <h1>Frequently Asked Questions</h1>
    <h3>Q1. What are the college timings?</h3>
    <p>A: 9 AM to 4 PM.</p>

    <h3>Q2. Is hostel available?</h3>
    <p>A: Yes, hostel facilities are available.</p>

    <h3>Q3. Is transportation available?</h3>
    <p>A: Yes, college bus facilities are available.</p>
    """


# 4. Library Route
@app.route("/library")
def library():
    return """
    <h1>College Library</h1>
    <p>Library opens at 9 AM.</p>
    <p>Library closes at 5 PM.</p>
    <p>Students can borrow books using their library ID.</p>
    """


# 5. Admission Route
@app.route("/admission")
def admission():
    return """
    <h1>Admission Details</h1>
    <p>Admissions are open for eligible students.</p>
    <p>Students should submit their academic certificates.</p>
    <p>For more details, contact the admission office.</p>
    """


# 6. Courses Route
@app.route("/courses")
def courses():
    return """
    <h1>Available Courses</h1>
    <ul>
        <li>Computer Science Engineering</li>
        <li>Information Technology</li>
        <li>Mechanical Engineering</li>
        <li>Electrical and Electronics Engineering</li>
        <li>Electronics and Communication Engineering</li>
    </ul>
    """


# 7. Contact Route
@app.route("/contact")
def contact():
    return """
    <h1>Contact Us</h1>
    <p>Email: college@example.com</p>
    <p>Phone: 9876543210</p>
    <p>Address: Trichy, Tamil Nadu.</p>
    """


# 8. Events Route
@app.route("/events")
def events():
    return """
    <h1>College Events</h1>
    <ul>
        <li>Annual Day</li>
        <li>Sports Day</li>
        <li>Technical Symposium</li>
        <li>Cultural Fest</li>
        <li>Workshop</li>
    </ul>
    """


# 9. Exam Route
@app.route("/exam")
def exam():
    return """
    <h1>Examination Details</h1>
    <p>Semester examinations are conducted regularly.</p>
    <p>Students should check the exam timetable.</p>
    <p>Hall tickets are available through the college office.</p>
    """


# 10. Placements Route
@app.route("/placements")
def placements():
    return """
    <h1>Placement Details</h1>
    <p>Our college provides placement training.</p>
    <ul>
        <li>Aptitude Training</li>
        <li>Technical Interview Preparation</li>
        <li>Communication Skills</li>
        <li>Mock Interviews</li>
        <li>Campus Recruitment</li>
    </ul>
    """


# Run the Flask Application
if __name__ == "__main__":
    app.run(debug=True)
