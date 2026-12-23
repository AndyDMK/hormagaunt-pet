# Hormagaunt

A yellow-eyed pixel-art Tyranid companion for ChatGPT Work mode. It waves a scythe, ducks into a crouch when a task fails, and turns its head to follow the cursor.

![Hormagaunt cycling through its animations and gaze directions](all.gif)

[![Adopt Hormagaunt in ChatGPT](https://img.shields.io/badge/Adopt_Hormagaunt_in_ChatGPT-116B54?style=for-the-badge)](https://chatgpt.com/s/sharepet_6b2c1aec1bfc8191b9318a5f7502a3d0)

Open the link and sign in to ChatGPT to adopt your own copy. Then ask in Work mode:

> Make Hormagaunt my active pet.

If the link opens a regular chat, paste the [adoption link](https://chatgpt.com/s/sharepet_6b2c1aec1bfc8191b9318a5f7502a3d0) into a chat with Work Pets available and ask ChatGPT to adopt and activate the pet.

## Manual setup with the sprite sheet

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

## Credits

Unofficial fan art created with ChatGPT from a supplied miniature reference. Tyranids and Warhammer 40,000 belong to Games Workshop. This project has no affiliation with Games Workshop or OpenAI.
