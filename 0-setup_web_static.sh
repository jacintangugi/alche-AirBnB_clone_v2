#!/usr/bin/env bash
# Sets up a web server for the deployment of web_static.

if ! command -v nginx > /dev/null 2>&1; then
    apt-get update
    apt-get install -y nginx
fi

mkdir -p /data/web_static/releases/test/ /data/web_static/shared/

cat > /data/web_static/releases/test/index.html << EOF
<html>
  <head>
  </head>
  <body>
    Holberton School
  </body>
</html>
EOF

rm -rf /data/web_static/current
ln -s /data/web_static/releases/test /data/web_static/current

chown -R ubuntu:ubuntu /data/

config=/etc/nginx/sites-available/default
if ! grep -q "location /hbnb_static" "$config"; then
    sed -i '0,/^[[:space:]]*server {/s//&\n\tlocation \/hbnb_static {\n\t\talias \/data\/web_static\/current;\n\t}\n/' "$config"
fi

service nginx restart

exit 0
