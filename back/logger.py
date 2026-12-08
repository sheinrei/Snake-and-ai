import os
import sys
from datetime import datetime

loger_active = False


class MarkdownLogger:
    """
    Capture les print() et les écrit simultanément
    dans le terminal et dans un fichier Markdown.
    """

    def __init__(self, filepath, title="Entraînement Snake"):
        
        if not loger_active:
            return 
        
        self.filepath = filepath
        self.title = title
        self.file = None
        self.original_stdout = None

    def __enter__(self):
        os.makedirs(os.path.dirname(self.filepath), exist_ok=True)

        self.file = open(self.filepath, "a", encoding="utf-8")
        self.original_stdout = sys.stdout

        # En-tête Markdown
        self.file.write(
            f"\n\n## {self.title}\n\n"
            f"<small>{datetime.now().strftime('%d/%m/%Y %H:%M:%S')}</small>\n\n"
            "```text\n"
        )
        self.file.flush()

        sys.stdout = self

        return self

    def write(self, message):
        self.original_stdout.write(message)
        self.file.write(message)

    def flush(self):
        self.original_stdout.flush()
        self.file.flush()

    def __exit__(self, exc_type, exc_value, traceback):
        self.file.write("\n```\n")
        self.file.flush()

        sys.stdout = self.original_stdout

        self.file.close()