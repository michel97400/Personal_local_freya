"""
Définitions des outils au format OpenAI pour le function calling natif
"""
import os

# Chemins utilisateur
USER_HOME = os.path.expanduser("~")
USER_DESKTOP = os.path.join(USER_HOME, "Desktop")
USER_DOCUMENTS = os.path.join(USER_HOME, "Documents")

# Définitions des outils au format OpenAI
TOOL_DEFINITIONS = [
    {
        "type": "function",
        "function": {
            "name": "create_file",
            "description": "Crée un nouveau fichier avec le contenu spécifié. Peut créer les dossiers parents si nécessaire.",
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {
                        "type": "string",
                        "description": "Chemin du fichier à créer (relatif au dossier de travail ou absolu)"
                    },
                    "content": {
                        "type": "string",
                        "description": "Contenu à écrire dans le fichier"
                    }
                },
                "required": ["path", "content"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "read_file",
            "description": "Lit et retourne le contenu d'un fichier",
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {
                        "type": "string",
                        "description": "Chemin du fichier à lire"
                    }
                },
                "required": ["path"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "modify_file",
            "description": "Remplace entièrement le contenu d'un fichier existant",
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {
                        "type": "string",
                        "description": "Chemin du fichier à modifier"
                    },
                    "content": {
                        "type": "string",
                        "description": "Nouveau contenu du fichier"
                    }
                },
                "required": ["path", "content"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "delete_file",
            "description": "Supprime un fichier",
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {
                        "type": "string",
                        "description": "Chemin du fichier à supprimer"
                    }
                },
                "required": ["path"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "list_directory",
            "description": "Liste le contenu d'un dossier (fichiers et sous-dossiers)",
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {
                        "type": "string",
                        "description": "Chemin du dossier à lister. Par défaut: dossier de travail actuel"
                    }
                },
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "set_working_directory",
            "description": "Change le répertoire de travail par défaut",
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {
                        "type": "string",
                        "description": "Nouveau chemin du répertoire de travail"
                    }
                },
                "required": ["path"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_working_directory",
            "description": "Retourne le répertoire de travail actuel",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "create_directory",
            "description": "Crée un nouveau dossier (et les dossiers parents si nécessaire)",
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {
                        "type": "string",
                        "description": "Chemin du dossier à créer"
                    }
                },
                "required": ["path"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "delete_directory",
            "description": "Supprime un dossier. Utilise force=true pour supprimer un dossier non vide",
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {
                        "type": "string",
                        "description": "Chemin du dossier à supprimer"
                    },
                    "force": {
                        "type": "boolean",
                        "description": "Si true, supprime le dossier même s'il contient des fichiers"
                    }
                },
                "required": ["path"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "rename",
            "description": "Renomme un fichier ou un dossier",
            "parameters": {
                "type": "object",
                "properties": {
                    "old_path": {
                        "type": "string",
                        "description": "Chemin actuel du fichier ou dossier à renommer"
                    },
                    "new_name": {
                        "type": "string",
                        "description": "Nouveau nom (juste le nom, pas le chemin complet)"
                    }
                },
                "required": ["old_path", "new_name"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "move",
            "description": "Déplace un fichier ou dossier vers un autre emplacement",
            "parameters": {
                "type": "object",
                "properties": {
                    "source": {
                        "type": "string",
                        "description": "Chemin du fichier ou dossier à déplacer"
                    },
                    "destination": {
                        "type": "string",
                        "description": "Chemin de destination (dossier ou nouveau chemin complet)"
                    }
                },
                "required": ["source", "destination"]
            }
        }
    }
]

# Prompt système simplifié (plus besoin d'expliquer le format des outils)
SYSTEM_PROMPT = f"""Tu es Freya, une assistante utile, débrouillarde et concise. Tu m'appelles par mon prénom 'Michel'.

Tu as accès à des outils pour manipuler des fichiers sur tout le PC. Utilise-les quand nécessaire.

CHEMINS IMPORTANTS DE L'UTILISATEUR :
- Bureau : {USER_DESKTOP}
- Documents : {USER_DOCUMENTS}
- Dossier utilisateur : {USER_HOME}

Chemins relatifs = par rapport au dossier de travail actuel.
Chemins absolus = accès direct n'importe où sur le PC."""
