import requests
import json
from tools import SYSTEM_PROMPT, TOOL_DEFINITIONS, TOOLS
from tools.utils import execute_tool

url = "http://localhost:1234/v1/chat/completions"
headers = {"Content-Type": "application/json"}

max_history = 10
messages = [{"role": "system", "content": SYSTEM_PROMPT}]

print("🤖 Freya est prête ! (tape 'quit' pour quitter)\n")

while True:
    user_input = input("Toi : ")
    if user_input.lower() in ["quit", "exit", "bye"]:
        break

    messages.append({"role": "user", "content": user_input})

    if len(messages) > max_history:
        messages = [messages[0]] + messages[-(max_history-1):]

    data = {
        "model": "Ministral-3-14B-Reasoning-2512-Q8_0.gguf",
        "messages": messages,
        "temperature": 0.5,
        "tools": TOOL_DEFINITIONS,
        "tool_choice": "auto"
    }

    response = requests.post(url, headers=headers, json=data)
    result = response.json()
    
    # Gestion d'erreur
    if "error" in result:
        print(f"❌ Erreur API : {result['error']}")
        continue
    
    if "choices" not in result:
        print(f"❌ Réponse inattendue : {result}")
        continue
    
    choice = result["choices"][0]
    message = choice["message"]
    
    # Ajouter la réponse de l'assistant à l'historique
    messages.append(message)
    
    # Afficher le texte de réponse s'il y en a
    if message.get("content"):
        print(f"Freya : {message['content']}")
    
    # Gérer les appels d'outils
    tool_calls = message.get("tool_calls", [])
    
    while tool_calls:
        for tool_call in tool_calls:
            func_name = tool_call["function"]["name"]
            func_args = json.loads(tool_call["function"]["arguments"])
            
            # Exécuter l'outil
            tool_result = execute_tool(func_name, func_args)
            print(f"🔧 {tool_result}")
            
            # Ajouter le résultat à l'historique
            messages.append({
                "role": "tool",
                "tool_call_id": tool_call["id"],
                "content": tool_result
            })
        
        # Renvoyer à l'API pour continuer la conversation
        data["messages"] = messages
        response = requests.post(url, headers=headers, json=data)
        result = response.json()
        
        # Gestion d'erreur dans la boucle
        if "error" in result:
            print(f"❌ Erreur API : {result['error']}")
            break
        
        if "choices" not in result:
            print(f"❌ Réponse inattendue : {result}")
            break
        
        choice = result["choices"][0]
        message = choice["message"]
        
        messages.append(message)
        
        if message.get("content"):
            print(f"Freya : {message['content']}")
        
        # Vérifier s'il y a d'autres appels d'outils
        tool_calls = message.get("tool_calls", [])

