#Felix Lee
#1701
#Assignment 2 Part 2 main.py

from assignment2_module import mean, median, get_current_data, two_worst, percent_good

def display_stats(label: str, locations: list, values: list) -> None:
    m: float = mean(values)
    med: float = median(values)
    worst: list = two_worst(locations, values)
    pct: float = percent_good(values)

    print("Mean AQI: " + str(round(m, 1)))
    print("Median AQI: " + str(round(med, 1)))
    if len(worst) >= 2:
        print("Worst 2 locations: " + worst[0] + ", " + worst[1])
    elif len(worst) == 1:
        print("Worst location: " + worst[0])
    else:
        print("No locations available.")
    print("Percentage Good (AQI ≤ 50): " + str(round(pct, 1)) + "%")

def main() -> None:
 #From table
    locations: list = [
        "Airdrie",
        "Banff South of Bow River",
        "Calgary Varsity",
        "Jasper",
        "Leduc sensor",
        "Lethbridge",
        "Medicine Hat",
        "Red Deer - Riverside",
        "St. Albert",
        "White Avenue"
    ]

    june9_data: list = [141, 46, 153, 98, 68, 131, 155, 151, 79, 146]
    print("Part 2: Air Quality Analysis")
    print("Please enter the CURRENT AQI for each location.\n")
    current_data: list = get_current_data(locations)
    display_stats("June 9, 2025 Data", locations, june9_data)
    display_stats("Current Data", locations, current_data)
main()
