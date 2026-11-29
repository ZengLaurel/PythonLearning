
def calculateDaysBetweenDates(date1, date2):
    from datetime import datetime

    # Define the date format
    date_format = "%Y-%m-%d"

    # Convert string dates to datetime objects
    d1 = datetime.strptime(date1, date_format)
    d2 = datetime.strptime(date2, date_format)

    # Calculate the difference in days
    delta = abs((d2 - d1).days)

    return delta
