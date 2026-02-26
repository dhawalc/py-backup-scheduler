# utils.py

import os
import shutil
from datetime import datetime
from typing import Union, List

def get_backup_path(target: str) -> str:
    """Generate a backup path based on the target and current timestamp."""
    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
    return os.path.join("backups", f"{target}_{timestamp}")

def compress_file(file_path: str, output_path: Union[str, None] = None) -> str:
    """Compress a file using gzip."""
    if not output_path:
        output_path = f"{file_path}.gz"
    
    with open(file_path, 'rb') as f_in:
        with open(output_path, 'wb') as f_out:
            shutil.copyfileobj(f_in, f_out)
    
    return output_path

def encrypt_file(file_path: str, key: bytes) -> str:
    """Encrypt a file using Fernet symmetric encryption."""
    from cryptography.fernet import Fernet
    
    if not os.path.exists("encryption.key"):
        key = Fernet.generate_key()
        with open("encryption.key", "wb") as key_file:
            key_file.write(key)
    else:
        with open("encryption.key", "rb") as key_file:
            key = key_file.read()
    
    fernet = Fernet(key)
    encrypted_path = file_path + ".enc"
    
    with open(file_path, 'rb') as file:
        file_data = file.read()
    
    encrypted_data = fernet.encrypt(file_data)
    with open(encrypted_path, 'wb') as encrypted_file:
        encrypted_file.write(encrypted_data)
    
    return encrypted_path

def list_files_in_directory(directory: str) -> List[str]:
    """List all files in a directory."""
    if not os.path.exists(directory):
        raise FileNotFoundError(f"Directory {directory} does not exist")
    
    return [f for f in os.listdir(directory) if os.path.isfile(os.path.join(directory, f))]