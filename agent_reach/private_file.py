"""Replace a local credential file only after a complete private write."""

import os
from contextlib import contextmanager
from pathlib import Path
from tempfile import NamedTemporaryFile


@contextmanager
def private_writer(path):
    with NamedTemporaryFile(
        mode="w", encoding="utf-8", dir=Path(path).parent, delete=False
    ) as stream:
        temporary = Path(stream.name)
        try:
            yield stream
            stream.close()
            os.replace(temporary, path)
        finally:
            stream.close()
            temporary.unlink(missing_ok=True)
