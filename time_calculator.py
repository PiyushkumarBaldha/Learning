"""
Time Calculator - A utility to perform various time calculations
"""

def add_time(start_time, duration, start_day=None):
    """
    Add a duration to a start time and return the end time with the day of week.
    
    Args:
        start_time (str): Time in 'HH:MM AM/PM' format (e.g., '3:00 PM')
        duration (str): Duration in 'X days' or 'X' format (e.g., '2 days', '5 hours')
        start_day (str, optional): Day of the week (e.g., 'Monday')
    
    Returns:
        str: End time with day of week if provided, otherwise just the end time
    """
    days_of_week = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    
    # Parse start time
    time_parts = start_time.split()
    time_value = time_parts[0]
    period = time_parts[1]
    hour, minute = map(int, time_value.split(':'))
    
    # Convert to 24-hour format
    if period == 'AM' and hour != 12:
        pass
    elif period == 'PM' and hour != 12:
        hour += 12
    elif period == 'AM' and hour == 12:
        hour = 0
    
    # Parse duration
    duration_parts = duration.split()
    amount = int(duration_parts[0])
    unit = duration_parts[1].lower() if len(duration_parts) > 1 else 'hours'
    
    # Convert duration to hours and days
    if 'day' in unit:
        days_to_add = amount
        hours_to_add = 0
    elif 'hour' in unit:
        days_to_add = amount // 24
        hours_to_add = amount % 24
    elif 'minute' in unit:
        hours_to_add = amount // 60
        days_to_add = hours_to_add // 24
        hours_to_add = hours_to_add % 24
    else:
        hours_to_add = amount
        days_to_add = 0
    
    # Calculate total minutes
    total_minutes = hour * 60 + minute + hours_to_add * 60
    
    # Calculate days and remainder
    extra_days = total_minutes // (24 * 60)
    total_minutes %= (24 * 60)
    total_days = days_to_add + extra_days
    
    # Convert back to hours and minutes
    new_hour = total_minutes // 60
    new_minute = total_minutes % 60
    
    # Convert to 12-hour format
    new_period = 'AM' if new_hour < 12 else 'PM'
    if new_hour == 0:
        new_hour = 12
    elif new_hour > 12:
        new_hour -= 12
    
    # Format time
    end_time = f"{new_hour}:{new_minute:02d} {new_period}"
    
    # Calculate day of week if provided
    if start_day:
        start_day_index = days_of_week.index(start_day.capitalize())
        end_day_index = (start_day_index + total_days) % 7
        end_day = days_of_week[end_day_index]
        
        if total_days == 0:
            return end_time
        elif total_days == 1:
            return f"{end_time}, next day"
        else:
            return f"{end_time}, {total_days} days later"
    
    return end_time


def time_difference(time1, time2):
    """
    Calculate the difference between two times.
    
    Args:
        time1 (str): First time in 'HH:MM AM/PM' format
        time2 (str): Second time in 'HH:MM AM/PM' format
    
    Returns:
        dict: Difference in hours and minutes
    """
    def convert_to_minutes(time_str):
        time_parts = time_str.split()
        time_value = time_parts[0]
        period = time_parts[1]
        hour, minute = map(int, time_value.split(':'))
        
        if period == 'PM' and hour != 12:
            hour += 12
        elif period == 'AM' and hour == 12:
            hour = 0
        
        return hour * 60 + minute
    
    minutes1 = convert_to_minutes(time1)
    minutes2 = convert_to_minutes(time2)
    
    diff = abs(minutes2 - minutes1)
    hours = diff // 60
    minutes = diff % 60
    
    return {'hours': hours, 'minutes': minutes}


def seconds_to_time(seconds):
    """
    Convert seconds to HH:MM:SS format.
    
    Args:
        seconds (int): Number of seconds
    
    Returns:
        str: Time in 'HH:MM:SS' format
    """
    hours = seconds // 3600
    minutes = (seconds % 3600) // 60
    secs = seconds % 60
    
    return f"{hours:02d}:{minutes:02d}:{secs:02d}"


def time_to_seconds(time_str):
    """
    Convert time string to seconds.
    
    Args:
        time_str (str): Time in 'HH:MM:SS' format
    
    Returns:
        int: Total seconds
    """
    parts = time_str.split(':')
    hours = int(parts[0])
    minutes = int(parts[1]) if len(parts) > 1 else 0
    seconds = int(parts[2]) if len(parts) > 2 else 0
    
    return hours * 3600 + minutes * 60 + seconds


# Example usage
if __name__ == "__main__":
    print("=== Time Calculator ===\n")
    
    # Example 1: Add time with day
    print("Example 1: Add duration to start time")
    result = add_time("3:00 PM", "2 days", "Monday")
    print(f"Start: 3:00 PM on Monday + 2 days")
    print(f"End: {result}\n")
    
    # Example 2: Add hours
    print("Example 2: Add hours")
    result = add_time("8:00 AM", "5 hours")
    print(f"Start: 8:00 AM + 5 hours")
    print(f"End: {result}\n")
    
    # Example 3: Time difference
    print("Example 3: Calculate time difference")
    diff = time_difference("2:00 PM", "5:00 PM")
    print(f"Difference between 2:00 PM and 5:00 PM: {diff['hours']} hours and {diff['minutes']} minutes\n")
    
    # Example 4: Seconds to time
    print("Example 4: Convert seconds to time format")
    time_format = seconds_to_time(3665)
    print(f"3665 seconds = {time_format}\n")
    
    # Example 5: Time to seconds
    print("Example 5: Convert time to seconds")
    seconds = time_to_seconds("01:01:05")
    print(f"01:01:05 = {seconds} seconds")
