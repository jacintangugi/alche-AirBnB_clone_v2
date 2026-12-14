#!/usr/bin/python3
"""Fabric script that packs the web_static folder into a tgz archive."""
from datetime import datetime
from fabric.api import local, settings


def do_pack():
    """Create a tgz archive of web_static and return its path, or None."""
    stamp = datetime.now().strftime("%Y%m%d%H%M%S")
    path = "versions/web_static_{}.tgz".format(stamp)

    with settings(warn_only=True):
        if local("mkdir -p versions").failed:
            return None
        if local("tar -cvzf {} web_static".format(path)).failed:
            return None
    return path
