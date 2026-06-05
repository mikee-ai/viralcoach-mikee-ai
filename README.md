# viralcoach.mikee.ai

FastAPI landing + email opt-in + token-gated bundle download.

## Stack

| layer | what |
|---|---|
| container | `viralcoach-mikee-ai` (python:3.12-slim) |
| port | `127.0.0.1:8011 → :8088` |
| tunnel | spark (`28075bbd-ab76-4ec2-8b15-f0c1128b7cf2`) |
| storage | SQLite at `data/viral-coach-site.db` |
| bundle | `bundle/viral-coach-starter.zip` (read-only mount) |
| mailer | console by default; flip to `resend` after setting `RESEND_API_KEY` |

## Commands

```bash
cd ~/srv/viralcoach.mikee.ai

# build + start
echo "<sudo-pw>" | sudo -S docker compose up -d --build

# logs
sudo docker logs -f viralcoach-mikee-ai

# health
curl http://127.0.0.1:8011/healthz

# rebuild bundle (re-extracts from ~/projects/viral-coach-agent)
( cd bundle && bash ./build.sh )

# stop
sudo docker compose down

# update + restart
sudo docker compose up -d --build
```

## Switching mailer to Resend

```
# in .env
MAILER=resend
RESEND_API_KEY=re_xxxxxxxxxxxxxxxxxxxxx
MAIL_FROM=Viral Coach Agent <hi@mikee.ai>

# then
sudo docker compose restart web
```

## Source

Code edits live at `~/projects/viral-coach-agent/site/server/`. After edits:

```bash
rsync -a --delete ~/projects/viral-coach-agent/site/server/ ~/srv/viralcoach.mikee.ai/app/
sudo docker compose up -d --build
```

(Or just edit `~/srv/viralcoach.mikee.ai/app/` directly — that's the runtime copy.)

## Admin

```
https://viralcoach.mikee.ai/admin?token=<TOKEN_SECRET-from-.env>
```
