"""
Outils de manipulation de fichiers et dossiers
"""
import os

# Répertoire de travail par défaut (dossier du projet)
WORKING_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Dossiers système protégés (ne pas modifier/supprimer)
PROTECTED_PATHS = [
    "C:\\Windows",
    "C:\\Program Files",
    "C:\\Program Files (x86)",
    "C:\\ProgramData",
    "C:\\System Volume Information",
    "C:\\$Recycle.Bin",
    "C:\\Recovery",
    "C:\\Boot",
    "C:\\EFI",
    os.path.expanduser("~\\AppData\\Local\\Microsoft"),
    os.path.expanduser("~\\AppData\\Roaming\\Microsoft"),
    os.path.expanduser("~\\NTUSER.DAT"),
]


def is_protected(path: str) -> bool:
    """Vérifie si un chemin est dans une zone protégée"""
    path_lower = os.path.abspath(path).lower()
    for protected in PROTECTED_PATHS:
        if path_lower.startswith(protected.lower()):
            return True
    return False


def resolve_path(path: str) -> str:
    """Résout un chemin : absolu ou relatif au WORKING_DIR"""
    if os.path.isabs(path):
        return path
    return os.path.join(WORKING_DIR, path)


def set_working_directory(path: str) -> str:
    """Change le répertoire de travail par défaut"""
    global WORKING_DIR
    resolved = resolve_path(path)
    if os.path.isdir(resolved):
        WORKING_DIR = resolved
        return f"✅ Répertoire de travail changé : {WORKING_DIR}"
    return f"❌ Dossier non trouvé : {resolved}"


def get_working_directory() -> str:
    """Retourne le répertoire de travail actuel"""
    return f"📂 Répertoire actuel : {WORKING_DIR}"


def create_file(path: str, content: str) -> str:
    """Crée un fichier avec le contenu spécifié"""
    try:
        full_path = resolve_path(path)
        if os.path.dirname(full_path):
            os.makedirs(os.path.dirname(full_path), exist_ok=True)
        with open(full_path, 'w', encoding='utf-8') as f:
            f.write(content)
        return f"✅ Fichier créé : {full_path}"
    except Exception as e:
        return f"❌ Erreur création : {e}"


def read_file(path: str) -> str:
    """Lit le contenu d'un fichier"""
    try:
        full_path = resolve_path(path)
        with open(full_path, 'r', encoding='utf-8') as f:
            return f"📄 Contenu de {full_path}:\n{f.read()}"
    except Exception as e:
        return f"❌ Erreur lecture : {e}"


def modify_file(path: str, content: str) -> str:
    """Remplace le contenu d'un fichier existant"""
    try:
        full_path = resolve_path(path)
        if is_protected(full_path):
            return f"🚫 PROTÉGÉ : Impossible de modifier {full_path} (fichier système)"
        if not os.path.exists(full_path):
            return f"❌ Fichier non trouvé : {full_path}"
        with open(full_path, 'w', encoding='utf-8') as f:
            f.write(content)
        return f"✅ Fichier modifié : {full_path}"
    except Exception as e:
        return f"❌ Erreur modification : {e}"


def delete_file(path: str) -> str:
    """Supprime un fichier"""
    try:
        full_path = resolve_path(path)
        if is_protected(full_path):
            return f"🚫 PROTÉGÉ : Impossible de supprimer {full_path} (fichier système)"
        os.remove(full_path)
        return f"✅ Fichier supprimé : {full_path}"
    except Exception as e:
        return f"❌ Erreur suppression : {e}"


def list_directory(path: str = ".") -> str:
    """Liste le contenu d'un dossier"""
    try:
        full_path = resolve_path(path) if path != "." else WORKING_DIR
        items = os.listdir(full_path)
        
        # Séparer dossiers et fichiers
        folders = []
        files = []
        for item in items:
            item_path = os.path.join(full_path, item)
            if os.path.isdir(item_path):
                folders.append(f"  📁 {item}/")
            else:
                files.append(f"  📄 {item}")
        
        # Trier alphabétiquement et mettre dossiers en premier
        folders.sort(key=str.lower)
        files.sort(key=str.lower)
        
        result = [f"📂 Contenu de {full_path}:\n"]
        result.extend(folders)
        result.extend(files)
        
        return "\n".join(result) if len(result) > 1 else "Dossier vide"
    except Exception as e:
        return f"❌ Erreur : {e}"


def create_directory(path: str) -> str:
    """Crée un dossier (et les parents si nécessaire)"""
    try:
        full_path = resolve_path(path)
        os.makedirs(full_path, exist_ok=True)
        return f"✅ Dossier créé : {full_path}"
    except Exception as e:
        return f"❌ Erreur création dossier : {e}"


def delete_directory(path: str, force: bool = False) -> str:
    """Supprime un dossier (force=True pour supprimer même si non vide)"""
    try:
        full_path = resolve_path(path)
        if is_protected(full_path):
            return f"🚫 PROTÉGÉ : Impossible de supprimer {full_path} (dossier système)"
        if not os.path.exists(full_path):
            return f"❌ Dossier non trouvé : {full_path}"
        if not os.path.isdir(full_path):
            return f"❌ Ce n'est pas un dossier : {full_path}"
        
        if force:
            import shutil
            shutil.rmtree(full_path)
        else:
            os.rmdir(full_path)  # Échoue si non vide
        return f"✅ Dossier supprimé : {full_path}"
    except OSError as e:
        if "not empty" in str(e).lower() or "répertoire n'est pas vide" in str(e).lower():
            return f"❌ Dossier non vide : {full_path} (utilise force=true pour forcer)"
        return f"❌ Erreur suppression dossier : {e}"


def rename(old_path: str, new_name: str) -> str:
    """Renomme un fichier ou dossier"""
    try:
        full_old_path = resolve_path(old_path)
        if is_protected(full_old_path):
            return f"🚫 PROTÉGÉ : Impossible de renommer {full_old_path} (élément système)"
        if not os.path.exists(full_old_path):
            return f"❌ Fichier/dossier non trouvé : {full_old_path}"
        
        # Nouveau chemin dans le même dossier parent
        parent_dir = os.path.dirname(full_old_path)
        full_new_path = os.path.join(parent_dir, new_name)
        
        if os.path.exists(full_new_path):
            return f"❌ Un fichier/dossier existe déjà avec ce nom : {full_new_path}"
        
        os.rename(full_old_path, full_new_path)
        item_type = "Dossier" if os.path.isdir(full_new_path) else "Fichier"
        return f"✅ {item_type} renommé : {full_old_path} → {full_new_path}"
    except Exception as e:
        return f"❌ Erreur renommage : {e}"


def move(source: str, destination: str) -> str:
    """Déplace un fichier ou dossier vers un autre emplacement"""
    try:
        full_source = resolve_path(source)
        full_dest = resolve_path(destination)
        
        if is_protected(full_source):
            return f"🚫 PROTÉGÉ : Impossible de déplacer {full_source} (élément système)"
        
        if not os.path.exists(full_source):
            return f"❌ Source non trouvée : {full_source}"
        
        # Si destination est un dossier, garder le même nom
        if os.path.isdir(full_dest):
            full_dest = os.path.join(full_dest, os.path.basename(full_source))
        
        import shutil
        shutil.move(full_source, full_dest)
        item_type = "Dossier" if os.path.isdir(full_dest) else "Fichier"
        return f"✅ {item_type} déplacé : {full_source} → {full_dest}"
    except Exception as e:
        return f"❌ Erreur déplacement : {e}"
