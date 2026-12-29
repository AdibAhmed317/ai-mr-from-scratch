from datetime import datetime

def get_weather(city: str, unit: str = 'celsius') -> str:
    """Get the current weather for the city.

    Use this when the user asks about weather, temperature, rain, or wheather to carry an umbrella.

    Args:
        city: Name of the city, e.g. "Chittagong" or "Dhaka".
        unit: "celsius" or "fahrenheit". Defaults to celsius.

    Returns:
        A short description like "31°C, humid".
    """
    print(f"[tool] get_weather({city}, {unit})")
    fake = {"chittagong": 31, "dhaka": 29}
    temp = fake.get(city.lower())

    if temp is None:
        return "No data for that city"
    if unit == "fahrenheit":
        temp = temp * 9 / 5 + 32
        return f"{temp:.0f}°F"
    return f"{temp}°C"

def add_numbers(a: float, b: float) -> float:
    """Add two numbers together.

    Use this for any addition or sum the user asks for,
    e.g. "what's 45 plus 78" or "total of 12 and 30".

    Args:
        a: The first number.
        b: The second number.

    Returns:
        The sum of a and b.
    """
    print(f"[tool] add_numbers({a}, {b})")
    return a + b

def get_time() -> str:
    """Get the current local date and time.

    Use this when the user asks what time or date it is,
    or what day it is today.

    Returns:
        Date and time as "YYYY-MM-DD HH:MM".
    """
    print("[tool] get_time()")
    return datetime.now().strftime("%Y-%m-%d %H:%M")