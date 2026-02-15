#!/usr/bin/python3
from fabric.api import local
from datetime import datetime
import os

def do_pack():
    try:
        if not os.path.isdir("versions"):
            os.mkdir("versions")
        now = datetime.now().strftime("%Y%m%d%H%M%S")
        archive_path = "versions/web_static_{}.tgz".format(now)
        local("tar -cvzf {} web_static".format(archive_path))
        return archive_path
    except Exception:
        return None
