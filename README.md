# Sapphire Coast Now

Website and listings data for Sapphire Coast Now, a guide to new cafes, restaurants, places to visit and events on the NSW Sapphire Coast, from Bermagui and Tathra through Bega and Merimbula to Eden.

Same engine as Subic Now (gtp-dev2025/subic-now-data): PHP, no database, one JSON file drives everything.

## What's here

- `places.json`: all listings. Refreshed once a month.
- `site/`: the PHP website (PHP 7.4+).
- `deploy/pull-deploy.sh`: lets a server pull new versions from GitHub every 5 minutes.
- `.github/workflows/deploy.yml`: alternative push deploy by FTP/FTPS/SFTP (login in one secret, FTP_LOGIN).
- `deploy/logo-build.py`: rebuilds the logo SVGs.

## Deploying

Live address: **https://sapphirecoast.com**, on the same Apache server as subic.com/guide, folder `/var/www/goto/sapphirecoast`. The server pulls from GitHub (GitHub can't reach it over Tailscale).

### A. Server pulls from GitHub (what we use)

On the server, as root, once:

```sh
git clone https://github.com/gtp-dev2025/sapphire-coast /opt/sapphire-coast
WEBROOT=/var/www/goto/sapphirecoast sh /opt/sapphire-coast/deploy/pull-deploy.sh --install
cp /opt/sapphire-coast/deploy/apache-sapphirecoast.com.conf /etc/apache2/sites-available/sapphirecoast.com.conf
a2ensite sapphirecoast.com && apachectl configtest && systemctl reload apache2
```

Then in GoDaddy DNS, point `sapphirecoast.com` and `www` (A records) at the server's public IP (the same one subic.com uses), and once it resolves, add HTTPS:

```sh
certbot --apache -d sapphirecoast.com -d www.sapphirecoast.com
```

The cron job (`/etc/cron.d/sapphire-coast-now`) checks GitHub every 5 minutes. Log: `/var/log/sapphire-coast-now-deploy.log`.

### B. GitHub pushes to the server by FTP/SFTP

Every push to `main` that touches `site/` or `places.json` uploads the changes. Add **one** repository secret (**Settings > Secrets and variables > Actions > New repository secret**) named `FTP_LOGIN`, with one setting per line:

```
server: ftp.example.com.au
username: your-login
password: your-password
protocol: sftp
port: 22
dir: public_html/site
```

Only the first three lines are needed. `protocol` defaults to `ftps`; `dir` is the folder to upload into if the login doesn't land in the site folder. `name=value` and `FTP_SERVER:` style lines work too. The three separate secrets `FTP_SERVER`, `FTP_USERNAME` and `FTP_PASSWORD` still work if you prefer them. Without a login the workflow skips the upload and says what's missing. Uploads never delete anything on the server.

## Server-only settings

Put server-only settings in `site/config.local.php` (never uploaded or overwritten), e.g.

```php
<?php define('API_TOKEN', 'long-random-secret');
```

## Listings data

- Areas and their north-to-south order: `meta.areas` in `places.json`.
- Closed places: set `"status": "closed"` (hidden, not deleted).
- Stay & Book: hidden until `stays` lists at least one place with a GoTo `goto_id`. Prices use `meta.currency_symbol` (`$`).
- Photos: `image`, `image_credit` and optional `image_position`. Only use photos with a free licence or the owner's permission.

Raw URL: https://raw.githubusercontent.com/gtp-dev2025/sapphire-coast/main/places.json
