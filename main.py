          # ZAIROTICS MONITOR
from zairotics_monitor import get_system_status, check_alerts, generate_report

def main():

    status = get_system_status()
    generate_report(status)

    alert = check_alerts(status)
    print("\nStatus:", alert)

if __name__ == "__main__":
    main()


                # ZAIROTICS EVENT BUS

from zairotics_event_bus import EventBus
from zairotics_event_bus.events import send_notification, save_log, security_check

bus = EventBus()

bus.subscribe("user_login", send_notification)
bus.subscribe("user_login", save_log)
bus.subscribe("user_login", security_check)

bus.publish("user_login", {"user": "Admin"})



               # ZAIROTICS ASYNC ENGINE
import asyncio
from zairotics_async_engine import AsyncEngine

async def task1():
    await asyncio.sleep(1)
    return "Task1 Done"

async def task2():
    await asyncio.sleep(2)
    return "Task2 Done"

# Timeout wrapper function
async def run_with_timeout(coro, timeout):
    try:
        return await asyncio.wait_for(coro, timeout=timeout)
    except asyncio.TimeoutError:
        return "Task Timed Out"

async def main():
    engine = AsyncEngine()

    # Add tasks with timeout (2 seconds)
    engine.add_task(run_with_timeout(task1(), 5))
    engine.add_task(run_with_timeout(task2(), 4))

    results = await engine.run_all()

    print(results)

asyncio.run(main())


          # ZAIROTICS DATABASE CORE

from zairotics_database_core import DatabaseCore   # Support multiple databases 

# Create database object
db = DatabaseCore()

# Create table
db.execute_query("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT
)
""")

# Insert data
db.execute_query(
    "INSERT INTO users (name, email) VALUES (?, ?)",
    ("Admin", "admin@zairotics.com")
)

# Fetch data
users = db.fetch_all("SELECT * FROM users")

print("Users:")
for user in users:
    print(user)

# Close connection
db.close()


             # ZAIROTICS ORM LAYER -- CONTROL DATABASE USING PYTHON CLASS

from zairotics_orm_layer import BaseModel


# Create User Model
class User(BaseModel):
    table_name = "users"


# Step 1: Create Table
User.create_table("""
id INTEGER PRIMARY KEY AUTOINCREMENT,
name TEXT,
email TEXT
""")


# Step 2: Insert Data
User.insert(
    "name, email",
    ("Admin", "admin@zairotics.com")
)


# Step 3: Fetch Data
users = User.fetch_all()

print("Users:")
for user in users:
    print(user)



                   # ZAIROTICS RATE LIMITER

from zairotics_rate_limiter import RateLimiter

# Create limiter (5 requests per 10 seconds)
limiter = RateLimiter(max_requests=5, window_seconds=10)

user = "admin"

for i in range(7):
    if limiter.is_allowed(user):
        print(f"Request {i+1}: Allowed")
    else:
        print(f"Request {i+1}: Blocked - Rate limit exceeded")



          # ZAIROTICS TOKEN MANAGER

from zairotics_token_manager import TokenManager

# Create token manager (tokens valid for 30 seconds)
manager = TokenManager(expiry_seconds=30)

# Generate token
token = manager.generate_token("admin")

print("Generated Token:", token)

# Validate token
if manager.validate_token(token):
    print("Token is valid ")
else:
    print("Token is invalid")



         # ZAIROTICS AIHELPER

from zairotics_aihelper import (
    simple_summarize,
    count_tokens,
    format_conversation,
    PromptTemplate
)

def main():
    print("=== ZAIROTICS AI HELPER DEMO ===\n")

    text = "Python is powerful. It is easy to learn. It is widely used."

    # Summarizer
    summary = simple_summarize(text, sentences=2)
    print("Summary:")
    print(summary)
    print()

    # Token Counter
    tokens = count_tokens(text)
    print("Token Count:", tokens)
    print()

    # Prompt Template
    template = PromptTemplate("Explain {topic} in simple words.")
    prompt = template.format(topic="Artificial Intelligence")
    print("Generated Prompt:")
    print(prompt)
    print()

    # Conversation Formatter
    messages = [
        {"role": "user", "content": "Hello"},
        {"role": "assistant", "content": "Hi there!"}
    ]

    print("Conversation Format:")
    print(format_conversation(messages))

if __name__ == "__main__":
    main()


          # ZAIROTICS_URLTOOLS

from zairotics_urltools import (
    is_valid_url,
    parse_url,
    get_query_params,
    add_query_param
)

def main():
    url = "https://example.com/search?q=python"

    print("Is Valid:", is_valid_url(url))
    print("\nParsed URL:")
    print(parse_url(url))

    print("\nQuery Parameters:")
    print(get_query_params(url))

    print("\nNew URL:")
    new_url = add_query_param(url, "page", "2")
    print(new_url)

if __name__ == "__main__":
    main()


            # ZAIROTICS_STORAGE

from zairotics_storage import Storage

def main():
    store = Storage("mydata.json")

    # Save data
    store.set("name", "Zairotics")
    store.set("version", "1.0")

    # Retrieve data
    print("Name:", store.get("name"))
    print("All Data:", store.all())

    # Delete data
    store.delete("version")

    print("After Delete:", store.all())

if __name__ == "__main__":
    main()



    # ZAIROTICS KNOWLEDGEGRAPH

from zairotics_knowledgegraph import KnowledgeGraph, GraphVisualizer

def main():
    kg = KnowledgeGraph()

    kg.add_node("AI")
    kg.add_node("Data")
    kg.add_node("Robot")

    kg.add_edge("AI", "Data", "uses")
    kg.add_edge("Robot", "Data", "processes")

    # Visualize
    visualizer = GraphVisualizer(kg)
    visualizer.draw()

if __name__ == "__main__":
    main()



           # ZAIROTICS LOCALIZATION

from zairotics_localization import Position, Tracker

def main():
    pos = Position()

    tracker = Tracker(pos)

    # Robot moves
    tracker.move(5, 0)
    tracker.move(3, 4)

    print("Current Position:", pos.get_coordinates())
    print("Distance Traveled:", tracker.distance_traveled())

if __name__ == "__main__":
    main()


                # ZAIROTICS RECOMMENDER
    
from zairotics_recommender import Recommender, RealTimeRecommender

def main():
    rec = Recommender()

    rec.add_user("Rahul", ["Python", "AI", "ML"])
    rec.add_user("Amit", ["Python"])

    realtime = RealTimeRecommender(rec)

    result = realtime.user_action("Amit", "ML")

    print("User Name:", result["user"])
    print("Recommendations:", result["recommendations"])

if __name__ == "__main__":
    main()



          # ZAIROTICS FEATUREENGINE

from zairotics_featureengine import Scaler, Encoder, Normalizer

def main():
    numbers = [10, 20, 30, 40]

    scaled = Scaler.min_max_scale(numbers)  #Numbers were converted to the 0–1 range.
    print("Scaled:", scaled)

    categories = ["AI", "ML", "AI", "Data"]  #Encoded: Text was converted into numbers.
    encoded = Encoder.label_encode(categories)
    print("Encoded:", encoded)

    vector = [3, 4]
    normalized = Normalizer.normalize(vector)  #Normalized: The vector was converted into unit length.
    print("Normalized:", normalized)

if __name__ == "__main__":
    main()


             # ZAIROTICS RULE ENGINE      # take decision based on rule

from zairotics_rule_engine.rule_engine import RuleEngine
from zairotics_rule_engine.rule import Rule

def main():
    engine = RuleEngine()

    # Rule 1
    rule1 = Rule(
        condition=lambda x: x > 10,       
        action=lambda x: print("Value is greater than 10")
    )

    engine.add_rule(rule1)

    # Test Data
    engine.process(15)
    engine.process(5)

if __name__ == "__main__":
    main()



              # ZAIROTICS MODEL HUB

from zairotics_model_hub.model_hub import ModelHub

# Sample Models
def model_a(data):
    return f"Model A processed: {data}"

def model_b(data):
    return f"Model B processed: {data}"

def main():
    hub = ModelHub()

    # Register models
    hub.register_model("model_a", model_a)
    hub.register_model("model_b", model_b)

    print("Available Models:", hub.list_models())

    # Use model
    selected_model = hub.get_model("model_a")
    if selected_model:
        result = selected_model("Hello AI")
        print(result)

if __name__ == "__main__":
    main()