from dotenv import load_dotenv
load_dotenv()

from openai import OpenAI
client = OpenAI()

try:
    models = client.models.list()
    print("Success, models:", [m.id for m in models.data[:3]])
except Exception as e:
    import traceback
    traceback.print_exc()
