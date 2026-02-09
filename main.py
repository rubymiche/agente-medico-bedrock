import boto3
import json

# Conectarse a Bedrock
client = boto3.client("bedrock-runtime", region_name="us-east-1")

# Objetivo del agente
instructions = "Eres un médico que orienta al paciente de forma clara y responsable, sin dar diagnósticos definitivos."

print("🩺 DoctorVirtual (AWS Bedrock - Claude 3 Haiku)")
print("Escribe 'salir' para terminar.\n")

while True:
    user_message = input("Tú: ")

    if user_message.lower() == "salir":
        print("DoctorVirtual: Cuídate mucho 👋")
        break

    body = {
        "anthropic_version": "bedrock-2023-05-31",
        "system": instructions,
        "messages": [
            {"role": "user", "content": user_message}
        ],
        "max_tokens": 300,
        "temperature": 0.5
    }

    response = client.invoke_model(
        modelId="anthropic.claude-3-haiku-20240307-v1:0",
        body=json.dumps(body),
        contentType="application/json",
        accept="application/json"
    )

    result = json.loads(response["body"].read())
    reply = result["content"][0]["text"]

    print("DoctorVirtual:", reply)
