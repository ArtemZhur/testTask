from faker import Faker

fake = Faker()

def generate_test_message():
    return {"name": fake.name(), "email": fake.email(), "timestamp": fake.date_time().isoformat()}
