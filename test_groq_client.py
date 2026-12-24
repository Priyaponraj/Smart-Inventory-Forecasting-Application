
from ai.groq_client import (
    generate_response,
    test_groq_connection
)

print("\nGROQ API CONNECTION TEST")
print("=" * 50)

connection = test_groq_connection()

if connection["success"]:

    print("Status: CONNECTED")
    print("Response:", connection["message"])

    print("\nINVENTORY AI TEST")
    print("=" * 50)

    prompt = """
    Explain safety stock in simple terms.
    Give one retail business example.
    """

    answer = generate_response(prompt)

    print("\nAI RESPONSE:")
    print(answer)

else:
    print("Status: CONNECTION FAILED")
    print("Error:", connection["message"])

print("\nGROQ TEST COMPLETED")
