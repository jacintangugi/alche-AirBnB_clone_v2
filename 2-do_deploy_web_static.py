#!/usr/bin/python3
"""Fabric script that distributes an archive to the web servers."""
from os.path import basename, isfile, splitext
from fabric.api import env, put, run, settings

env.hosts = ["PUT_WEB_01_IP_HERE", "PUT_WEB_02_IP_HERE"]


def do_deploy(archive_path):
    """Upload an archive to a web server and make it the live release."""
    if not isfile(archive_path):
        return False

    filename = basename(archive_path)
    tmp = "/tmp/{}".format(filename)
    release = "/data/web_static/releases/{}".format(splitext(filename)[0])

    commands = [
        "mkdir -p {}/".format(release),
        "tar -xzf {} -C {}/".format(tmp, release),
        "rm {}".format(tmp),
        "mv {0}/web_static/* {0}/".format(release),
        "rm -rf {}/web_static".format(release),
        "rm -rf /data/web_static/current",
        "ln -s {}/ /data/web_static/current".format(release)
    ]

    with settings(warn_only=True):
        if put(archive_path, tmp).failed:
            return False
        for command in commands:
            if run(command).failed:
                return False

    print("New version deployed!")
    return True
