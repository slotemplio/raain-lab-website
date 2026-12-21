# RAAIN Lab website

Static site for the RAAIN Lab at the University of Vermont (plain HTML, CSS and a little JavaScript; no build step).

## How updates go live

The site is currently uploaded by hand with Cyberduck. The automatic upload described below is turned off (it only runs from the Actions tab).

1. Changes are made on a branch and proposed as a pull request.
2. When the pull request is merged into `main`, the **Deploy website** workflow uploads the site to the lab's web server over SFTP.
3. You can also re-run the upload any time from the **Actions** tab > **Deploy website** > **Run workflow**.

The upload only adds or replaces files. It never deletes anything on the server, so a removed page must also be deleted from the server by hand (e.g. in Cyberduck).

## Server secrets

Set under **Settings > Secrets and variables > Actions**:

| Secret | What it is |
| --- | --- |
| `SFTP_HOST` | Server address, as in Cyberduck |
| `SFTP_USERNAME` | Login name |
| `SFTP_KEY` | Private SSH key for uploads (its public half is in `~/.ssh/authorized_keys` on the server). Needed because UVM asks for Duo on off-campus password logins. |
| `SFTP_PASSWORD` | Login password (only used if `SFTP_KEY` is not set) |
| `SFTP_REMOTE_PATH` | Folder on the server that holds `index.html` |
| `SFTP_PORT` | Optional, defaults to 22 |
