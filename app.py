from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html', grade='--', fgrade='--', result='--', color='lightgray')

@app.route('/validateGrade', methods=['POST'])
def validateGrade():
    result = '[PASSED]'
    color = 'forestgreen'
    grade = int(request.form.get('grade'))
    if grade <= 100 and grade >= 99:
        fgrade = '- 1.00 -'
    elif grade <= 98 and grade >= 97:
        fgrade = '- 1.25 -'
    elif grade <= 96 and grade >= 94:
        fgrade = '- 1.50 -'
    elif grade <= 93 and grade >= 90:
        fgrade = '- 1.75 -'
    elif grade <= 89 and grade >= 87:
        fgrade = '- 2.00 -'
    elif grade <= 86 and grade >= 84:
        fgrade = '- 2.25 -'
    elif grade <= 83 and grade >= 81:
        fgrade = '- 2.50 -'
    elif grade <= 80 and grade >= 78: 
        fgrade = '- 2.75 -'
    elif grade <= 77 and grade >= 75:
        fgrade = '- 3.00 -'
    elif grade <= 74 and grade >= 50:
        fgrade = '- 5.00 -'
        result = '[FAILED]'
        color = 'crimson'
    return render_template('index.html', grade=grade, fgrade=fgrade, result=result, color=color)

if __name__ == '__main__':
    app.run(debug=True)
