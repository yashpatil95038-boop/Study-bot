# A simple command-line study bot with functions for fetching study resources and historical events.
# This bot demonstrates a basic, runnable Python script for a command-line application.

import datetime

def get_study_resources(topic):
    """
    Simulates a database of study resources for a given topic.
    In a real application, this would fetch data from a real database or API.
    """
    resources = {
        "python": [
            "Official Python Documentation: https://docs.python.org/",
            "Real Python tutorials: https://realpython.com/",
            "HackerRank for coding practice: https://www.hackerrank.com/domains/python",
            "Coursera's 'Python for Everybody' specialization"
        ],
        "gate": [
            "GATE Overflow for previous year questions: https://gateoverflow.in/",
            "NPTEL lectures on Computer Science topics",
            "GeeksforGeeks for core CS concepts: https://www.geeksforgeeks.org/gate-corner/",
            "Testbook for mock tests"
        ],
        "sde": [
            "LeetCode for interview prep: https://leetcode.com/",
            "Cracking the Coding Interview by Gayle Laakmann McDowell",
            "System Design Primer: https://github.com/donnemartin/system-design-primer",
            "HiredInTech for system design questions: https://www.hiredintech.com/system-design"
        ],
        "history": [
            "Khan Academy for world history: https://www.khanacademy.org/humanities/world-history",
            "History Channel website: https://www.history.com/",
            "Crash Course on YouTube for quick overviews: https://www.youtube.com/user/crashcourse",
            "Wikipedia for detailed historical events and figures"
        ]
    }
    return resources.get(topic.lower(), ["No resources found for that topic. Please try 'python', 'gate', 'sde', or 'history'."])

def get_historical_events(year):
    """
    Simulates fetching a historical event for a given year.
    In a real application, this would use an API like Wikipedia's.
    """
    events = {
        2004: "Facebook was founded by Mark Zuckerberg.",
        1969: "The first man, Neil Armstrong, walked on the moon.",
        1947: "India gained independence from British rule.",
        1991: "The World Wide Web was made publicly available."
    }
    return events.get(year, "No notable event found for that year. Try 2004, 1969, 1947, or 1991.")

def main():
    """
    Main function to run the study bot.
    """
    print("Hello! I'm your study bot. I can help you with study resources and historical facts.")
    print("You can ask me for resources, history, or type 'exit' to quit.")

    while True:
        user_input = input("\nHow can I help you? (e.g., 'resources python', 'history 1947', 'exit'): ").strip().lower()
        
        if user_input == "exit":
            print("Goodbye! Happy studying!")
            break
        
        parts = user_input.split()
        command = parts[0] if parts else ""
        
        if command == "resources" and len(parts) > 1:
            topic = parts[1]
            print(f"\nHere are some resources for {topic}:")
            for resource in get_study_resources(topic):
                print(f"- {resource}")
        elif command == "history" and len(parts) > 1:
            try:
                year = int(parts[1])
                event = get_historical_events(year)
                print(f"\nIn the year {year}: {event}")
            except ValueError:
                print("Please provide a valid year for the history command.")
        else:
            print("I'm sorry, I didn't understand that command. Please try again.")

if __name__ == "__main__":
    main()
