# Import de tous les outils depuis les modules
from .file_tools import (
    create_file,
    read_file,
    modify_file,
    delete_file,
    list_directory,
    set_working_directory,
    get_working_directory,
    create_directory,
    delete_directory,
    rename,
    move,
)
from .definitions import TOOL_DEFINITIONS, SYSTEM_PROMPT

# Registre central de tous les outils
TOOLS = {
    # File tools
    "create_file": create_file,
    "read_file": read_file,
    "modify_file": modify_file,
    "delete_file": delete_file,
    "list_directory": list_directory,
    "set_working_directory": set_working_directory,
    "get_working_directory": get_working_directory,
    "create_directory": create_directory,
    "delete_directory": delete_directory,
    "rename": rename,
    "move": move,
}
