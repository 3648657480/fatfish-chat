"""Build the Linux runtime-only tarball (no GGUF) with executable bits set."""
from __future__ import annotations

import io
import tarfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "release" / "fatfish-chat-v20-linux-stage"
OUT = ROOT / "release" / "fatfish-chat-linux-runtime.tar.gz"
TOP = "fatfish-chat-linux-runtime"


def main() -> None:
    files = []
    for p in SRC.rglob("*"):
        rel = p.relative_to(SRC)
        if p.name == "dafeiyu-unified-v20-Q4_K_M.gguf":
            continue
        if p.is_symlink():
            continue
        files.append((p, rel))
    files.sort(key=lambda x: str(x[1]))
    with tarfile.open(OUT, "w:gz", compresslevel=6) as tf:
        # top directory entry
        d = tarfile.TarInfo(TOP)
        d.type = tarfile.DIRTYPE
        d.mode = 0o755
        d.mtime = 0
        tf.addfile(d)
        seen_dirs = {TOP}
        for p, rel in files:
            arc = f"{TOP}/{rel.as_posix()}"
            # parent dirs (POSIX path only, no Windows separators)
            for i in range(1, len(rel.parts)):
                pas = TOP + "/" + "/".join(rel.parts[:i])
                if pas not in seen_dirs:
                    ti = tarfile.TarInfo(pas)
                    ti.type = tarfile.DIRTYPE
                    ti.mode = 0o755
                    ti.mtime = 0
                    tf.addfile(ti)
                    seen_dirs.add(pas)
            if p.is_dir():
                if arc not in seen_dirs:
                    ti = tarfile.TarInfo(arc)
                    ti.type = tarfile.DIRTYPE
                    ti.mode = 0o755
                    ti.mtime = 0
                    tf.addfile(ti)
                    seen_dirs.add(arc)
                continue
            data = p.read_bytes()
            ti = tarfile.TarInfo(arc)
            ti.size = len(data)
            ti.mtime = 0
            ti.uid = 0
            ti.gid = 0
            ti.uname = ""
            ti.gname = ""
            name = p.name
            if name.endswith(".sh") or (rel.parts[0] == "bin" and name == "llama-completion"):
                ti.mode = 0o755
            else:
                ti.mode = 0o644
            tf.addfile(ti, io.BytesIO(data))
    import hashlib

    h = hashlib.sha256(OUT.read_bytes()).hexdigest()
    print(f"wrote {OUT} size={OUT.stat().st_size} sha256={h}")


if __name__ == "__main__":
    main()







