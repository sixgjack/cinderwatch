# Hosting on tower.sixgjack.com

`server/app.py` (Python standard library only) serves the game and the leaderboard API.
The leaderboard lives in `deploy/data/leaderboard.sqlite`. Back that file up; nothing else holds state.

1. Cloudflare dashboard, account that owns **sixgjack.com**: Zero Trust → Networks → Tunnels →
   *Create a tunnel* → Cloudflared → name it `cinderwatch`. Copy the token from the install step.
2. `cp .env.example .env` and paste the token after `TUNNEL_TOKEN=`.
3. In the tunnel's **Public hostname** tab add: subdomain `tower`, domain `sixgjack.com`,
   service **HTTP** → `web:80`. Cloudflare creates the DNS record itself.
4. `docker compose up -d` in this folder.

Update after a new build: `python3 tools/build.py` in the repo root, then `docker compose restart web`.
The build writes `index.html` and the `packs/` folder (question packs other than HKDSE ICT, fetched on demand);
both are mounted into the container. Any other copy of the game must also get `index.html` and `packs/` side by side.

## Moderating names

Players register a public nickname and a 4–6 digit PIN. Rude names are refused, but check the list now and then:

    docker compose exec web python3 /app/server/app.py --list
    docker compose exec web python3 /app/server/app.py --hide NAME        # off the boards (--unhide to undo)
    docker compose exec web python3 /app/server/app.py --rename OLD NEW
    docker compose exec web python3 /app/server/app.py --reset-pin NAME   # prints a new PIN for a student who forgot
    docker compose exec web python3 /app/server/app.py --delete NAME      # removes the player and all their runs

Scores come from the browser, so a determined student could fake one. Hide or delete it if that happens.
