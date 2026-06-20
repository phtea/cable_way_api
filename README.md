Add cron to run task and update db:
```bash
crontab -e
```
```bash
*/5 * * * * cd /pathtoproject/cable_way_api && /pathtoproject/cable_way_api/venv/bin/python check.py
```

Host using cloudflared:
```bash
cloudflared tunnel --url http://127.0.0.1:8000
```
