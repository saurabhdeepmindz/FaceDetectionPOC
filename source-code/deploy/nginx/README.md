# Nginx HTTPS Setup for Azure Ubuntu VM

## 1. Azure Network Security Group (NSG)
Allow inbound traffic ONLY on:
- **TCP 80** (HTTP -> redirects to HTTPS + Let's Encrypt renewals)
- **TCP 443** (HTTPS -> Console and Recognition API)
- **TCP 22** (SSH restricted to your admin IP / Azure Bastion)

Do **not** open ports `3000`, `8000`, `8020`, `5432`, or `6379` — Docker binds them to `127.0.0.1` only.

## 2. DNS Records
Point two `A` records to your Azure VM's static Public IP:
- `fdapi.<your-domain>` -> Console (proxies `/admin/v1/*` internally to `admin-api`)
- `device.<your-domain>` -> Recognition / Device API

## 3. Install Nginx & Certbot (Ubuntu 24.04)
```bash
sudo apt-get update
sudo apt-get install -y nginx certbot
sudo mkdir -p /var/www/certbot
```

## 4. Issue TLS Certificates (First Time)
Stop Nginx briefly for standalone issuance (or start with an HTTP-only server block first):
```bash
sudo systemctl stop nginx
sudo certbot certonly --standalone \
  -d fdapi.<your-domain> \
  -d device.<your-domain> \
  --email you@<your-domain> --agree-tos --non-interactive
```

## 5. Enable `fdapi.conf`
```bash
sudo cp /opt/fdapi/source-code/deploy/nginx/fdapi.conf /etc/nginx/sites-available/fdapi.conf
sudo sed -i 's/CONSOLE_DOMAIN/fdapi.<your-domain>/g; s/DEVICE_DOMAIN/device.<your-domain>/g' /etc/nginx/sites-available/fdapi.conf
sudo ln -sf /etc/nginx/sites-available/fdapi.conf /etc/nginx/sites-enabled/fdapi.conf
sudo rm -f /etc/nginx/sites-enabled/default
sudo nginx -t && sudo systemctl enable --now nginx
```

## 6. Auto-Renewal Hook
Ensure Certbot reloads Nginx after automatic certificate renewal:
```bash
echo 'deploy-hook = systemctl reload nginx' | sudo tee -a /etc/letsencrypt/cli.ini
sudo certbot renew --dry-run
```
