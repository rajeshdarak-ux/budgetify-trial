from app import app


@app.route('/status')
def status():
    """Report that the app is running"""
    return "ok"


def month_label(date):
    """Return the year and month of a date written as YYYY-MM-DD"""
    return date[:7]
