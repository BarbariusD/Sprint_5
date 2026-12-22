import random
from faker import Faker

fake = Faker()

def generate_incorrect_password():
        password_length = random.randint(1,5)
        password = fake.password(length=password_length, special_chars=False, digits=False, upper_case=False)
        return password

def generate_correct_password():
        password_length = random.randint(6,10)
        password = fake.password(length=password_length, special_chars=False)
        return password

def generate_email():
        three_numbers = random.randint(100,999)
        email = f'varvarakartamysheva58{three_numbers}@gmail.com'
        return email


def generate_name():
        name = fake.first_name()
        return name
