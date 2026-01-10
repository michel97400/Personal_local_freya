"""
Fonctions utilitaires pour l'exécution des outils
"""
import json
from . import TOOLS


def execute_tool(name: str, arguments: dict) -> str:
    """Exécute un outil avec ses arguments"""
    if name not in TOOLS:
        return f"❌ Outil inconnu : {name}"
    
    func = TOOLS[name]
    
    try:
        # Outils avec path + content
        if name in ["create_file", "modify_file"]:
            return func(arguments.get("path"), arguments.get("content", ""))
        
        # Outils avec path seulement
        elif name in ["read_file", "delete_file", "set_working_directory"]:
            return func(arguments.get("path"))
        
        # Outils avec path optionnel
        elif name == "list_directory":
            return func(arguments.get("path", "."))
        
        # Outils sans paramètres
        elif name == "get_working_directory":
            return func()
        
        # Outils dossiers
        elif name == "create_directory":
            return func(arguments.get("path"))
        
        elif name == "delete_directory":
            return func(arguments.get("path"), arguments.get("force", False))
        
        # Renommer et déplacer
        elif name == "rename":
            return func(arguments.get("old_path"), arguments.get("new_name"))
        
        elif name == "move":
            return func(arguments.get("source"), arguments.get("destination"))
        
        else:
            return f"❌ Outil non implémenté : {name}"
    except Exception as e:
        return f"❌ Erreur lors de l'exécution de {name}: {e}"
