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

The site isn't hosted anywhere yet. When you pick a server, use **A** if it sits behind Tailscale, a home network or anywhere GitHub can't reach; use **B** for ordinary public hosting.

### A. Server pulls from GitHub (no passwords stored anywhere)

On the server, as root, once:

```sh
git clone https://github.com/gtp-dev2025/sapphire-coast /opt/sapphire-coast
WEBROOT=/var/www/sapphire-coast sh /opt/sapphire-coast/deploy/pull-deploy.sh --install
```

Change `WEBROOT` to the folder your web server serves for this site. That copies the site in now and adds a cron job (`/etc/cron.d/sapphire-coast-now`) that checks GitHub every 5 minutes. Log: `/var/log/sapphire-coast-now-deploy.log`. Needs git, tar and PHP. Set `WEBUSER=...` if the web server doesn't run as www-data/apache/nginx.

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

## Once it has an address

Set `SITE_URL` in `site/config.php` (no trailing slash). That switches on the canonical links and the Facebook share card.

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
