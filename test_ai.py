
from dotenv import load_dotenv
from openai import OpenAI

# Load API key from .env
load_dotenv()

# Create OpenAI client
client = OpenAI()

# Send a request to the AI model
response = client.responses.create(
    model="gpt-6.2-astra",
    input="Explain SEO in three simple sentences."
)

# Display the AI response
print(response.output_text)
