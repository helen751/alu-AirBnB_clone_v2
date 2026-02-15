#!/usr/bin/python3
from fabric.api import env, put, run
import os

env.hosts = ['web-01_ip', 'web-02_ip']

def do_deploy(archive_path):
    if not os.path.exists(archive_path):
        return False
    try:
        filename = archive_path.split("/")[-1]
        folder = filename.replace(".tgz", "")
        release_path = "/data/web_static/releases/{}/".format(folder)

        put(archive_path, "/tmp/{}".format(filename))
        run("mkdir -p {}".format(release_path))
        run("tar -xzf /tmp/{} -C {}".format(filename, release_path))
        run("rm /tmp/{}".format(filename))
        run("mv {}web_static/* {}".format(release_path, release_path))
        run("rm -rf {}web_static".format(release_path))
        run("rm -rf /data/web_static/current")
        run("ln -s {} /data/web_static/current".format(release_path))

        print("New version deployed!")
        return True
    except Exception:
        return False
