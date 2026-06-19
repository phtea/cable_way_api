Add cron to run task and update db:
```bash
crontab -e
```
```bash
*/5 * * * * cd /pathtoproject/cable_way_api && /pathtoproject/cable_way_api/venv/bin/python check.py >> check.log 2>&1
```
