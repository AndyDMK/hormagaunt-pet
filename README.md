# Hormagaunt

A yellow-eyed pixel-art Tyranid for ChatGPT Work mode and the Linux desktop. It waves a scythe, ducks into a crouch when a task fails, and turns its head to follow the cursor.

![Hormagaunt cycling through its animations and gaze directions](all.gif)

[![Adopt Hormagaunt in ChatGPT](https://img.shields.io/badge/Adopt_Hormagaunt_in_ChatGPT-116B54?style=for-the-badge)](https://chatgpt.com/s/sharepet_6b2c1aec1bfc8191b9318a5f7502a3d0)

Open the link and sign in to ChatGPT to adopt your own copy. Then ask in Work mode:

> Make Hormagaunt my active pet.

If the link opens a regular chat, paste the [adoption link](https://chatgpt.com/s/sharepet_6b2c1aec1bfc8191b9318a5f7502a3d0) into a chat with Work Pets available and ask ChatGPT to adopt and activate the pet.

## Claude Code, Codex and Gemini CLI on Linux

[Download the pack ZIP](https://github.com/AndyDMK/hormagaunt-pet/archive/refs/heads/main.zip) and extract it. Install [claude-pet](https://github.com/HaneulOscarLee/claude-pet#install) separately if you don't already have it. This third-party overlay displays the pet while you work. It requires X11 or XWayland.

From the extracted folder, install the pack with Python 3.10+ and try the demo.

```sh
sh install.sh
claude-pet use hormagaunt
claude-pet demo --pet hormagaunt
```

Press Ctrl+C to stop the demo. Run `claude-pet run --detach` for a standalone companion. The installer copies only `pet.json` and `spritesheet.webp` to `~/.claude/pets/hormagaunt/` and respects `CLAUDE_CONFIG_DIR`. One copy serves all three tools.

### React to agent activity

If you already use claude-pet hooks, selecting the pet is enough. Otherwise, choose the command for each agent you want to connect. Each command changes that agent’s settings. The Claude Code command also configures a status line.

| Agent | Optional setup |
| --- | --- |
| Claude Code | `claude-pet install-hooks --agent claude` |
| Codex | `claude-pet install-hooks --agent codex` |
| Gemini CLI | `claude-pet install-hooks --agent gemini` |

Start a fresh session. In Codex, review the new hooks with `/hooks`. See the [renderer documentation](https://github.com/HaneulOscarLee/claude-pet) for Wayland pointer limitations and hook removal.

### Other desktop tools

For a tool that reads Codex-style v2 packs, place `pet.json` and `spritesheet.webp` together in its `hormagaunt` folder. To use `~/.codex/pets/hormagaunt/` instead of the Claude directory, run `python3 install.py --target codex` (Windows with the Python launcher uses `py -3 install.py --target codex`). This respects `CODEX_HOME`.

The files are portable. You need a compatible renderer on each OS. The live overlay was tested on Linux with Hyprland and XWayland. Native Windows and macOS display support is unverified.

Reinstalling identical files is safe. If the destination differs, move it aside before upgrading. To remove the pack, switch pets and remove only the installed `hormagaunt` folder.

## ChatGPT manual setup

Download [pet.png](pet.png) at its original size. Attach it in a ChatGPT session with Work Pets available and ask:

> Create a custom pet named Hormagaunt using this existing v2 sprite sheet. Validate it and keep the original artwork.

The [animation preview](all.gif) plays in a browser without any dependencies. It uses a dark background for visibility. The sprite sheet itself is transparent. There’s a small shift as the head passes through the straight-up and straight-down poses.

## Sprite layout

The 1536 × 2288 PNG contains eight columns and eleven rows of 192 × 208 pixel cells. Read each row from left to right.

| Row (one-based) | Animation | Frames |
| --- | --- | --- |
| 1 | Idle, followed by a neutral pose | 6 + 1 |
| 2–3 | Run right, run left | 8 each |
| 4 | Wave | 4 |
| 5 | Jump | 5 |
| 6 | Failure | 8 |
| 7–9 | Wait, work, review | 6 each |
| 10–11 | Look clockwise from straight up | 16 total |

## Verify the pack

From the repository root with Python 3.10+ and Pillow 10+ with WebP support, run `python3 test_pack.py`. Expect two passing tests covering lossless PNG/WebP equality, cell layout, both installation paths, repeat installation and overwrite protection.

With claude-pet installed, run `claude-pet preview hormagaunt -o check.png` after setup. Expect v2, 192 × 208 cells, nine animations and 16 look poses. The renderer counts the neutral pose as a seventh idle frame. In the demo, check that the eyes stay yellow while the claws stay red. Step through all.gif and follow the two large scythes and two smaller claws through each pose. The smaller claws should flank the large pair in all 16 front views. In side views, check for overlap during crouches and for any claw popping out of place between frames.

## Credits

Unofficial fan art created with ChatGPT from a supplied miniature reference. Tyranids and Warhammer 40,000 belong to Games Workshop. This project has no affiliation with Games Workshop or OpenAI.
