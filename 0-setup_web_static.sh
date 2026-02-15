#!/usr/bin/env bash
# Sets up web servers for deployment of web_static

apt-get -y update
apt-get -y install nginx

mkdir -p /data/web_static/releases/test/
mkdir -p /data/web_static/shared/

echo "<html>
  <head>
  </head>
  <body>
    Holberton School
  </body>
</html>" > /data/web_static/releases/test/index.html

rm -rf /data/web_static/current
ln -s /data/web_static/releases/test/ /data/web_static/current

chown -R ubuntu:ubuntu /data/

if ! grep -q "hbnb_static" /etc/nginx/sites-available/default; then
    sed -i '/server_name _;/a \
    location /hbnb_static/ {\
        alias /data/web_static/current/;\
    }' /etc/nginx/sites-available/default
fi

service nginx restart

exit 0
