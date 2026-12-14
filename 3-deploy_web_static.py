#!/usr/bin/python3
"""Fabric script that creates and distributes an archive to web servers."""
from fabric.api import env, runs_once

do_pack = __import__("1-pack_web_static").do_pack
do_deploy = __import__("2-do_deploy_web_static").do_deploy

env.hosts = ["PUT_WEB_01_IP_HERE", "PUT_WEB_02_IP_HERE"]

_pack_once = runs_once(do_pack)


def deploy():
    """Pack web_static once and deploy the archive to each web server."""
    archive_path = _pack_once()
    if archive_path is None:
        return False
    return do_deploy(archive_path)
