# Town Story Engine — Episode 001 renderer

This patch adds a manually triggered GitHub Actions workflow that renders a 90-second vertical MP4 on a GitHub-hosted runner. The output is a stylized 2D/2.5D Roblox-inspired animation with visibly moving blocky characters, a neural English TTS line per scene, and matching burned-in captions.

## Install
Upload the contents of this patch ZIP into the root of `jesjoshua/town-story-engine`, preserving `.github/workflows/render-episode-001.yml`.

## Run
Open the repository → Actions → Render Episode 001 → Run workflow. When complete, open the run and download artifact `episode-001-final-mp4`.

The runner requires network access for Edge TTS. This is a procedural 2D/2.5D animation, not a native Roblox Studio render or fully rigged 3D character animation. Public-repository GitHub-hosted standard runners are documented as free and unlimited; availability and GitHub policy can change.
