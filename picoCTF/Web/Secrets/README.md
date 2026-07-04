# Secrets

A challenge by "**Geoffrey Njogu**", hidding is not securing.
[Challenge Link](https://learn.cylabacademy.org/library/296?page=1)
![category](https://shields.io/badge/Category-Web-blue) ![points](https://shields.io/badge/Points-200-lightgray) ![level](https://shields.io/badge/Level-Medium-yellow)

## Challenge Description
> We have several pages hidden. Can you find the one with the flag?.


## hints
- hint1:
  >folders folders folders

## My Solution:
1. I have started session and opened the challenge link (http://saturn.picoctf.net:52043/) in my browser.

![sessions](./screenshoots/secrets1.png)

2. for the very first step I viewed the source code of the page by pressing `Ctrl+U`, there  found a directory named `secrets/` that some files leads there.
![sessions](./screenshoots/secrets2.png)

3. then I have opened the `secrets` directory and found another directory named `hidden/` and opened it.
![sessions](./screenshoots/secrets3.png)

4. then I have opened the `hidden` directory and found login page, so I have also viewed it's source code and found that the login page is a fake page and in real dosn't do any authentication and just returns an error alert *'Thank you for the attempt but oops! try harder. better luck next time'*, Apart from this I found another directory named `superhidden/`, now as the **hint** said "folders folders folders" we fulfilled three directories.

5. then I have opened the `superhidden` directory and a page was there saying *'Finally. You found me. But can you see me'*, so we know its hidden in the source code, then used `Ctrl+U` to view the source code and finally found the flag in the source code.
![sessions](./screenshoots/secrets4.png)


<details>
<summary>Click to reveal flag</summary>

```picoCTF{succ3ss_@h3n1c@10n_790d2615}```
</details>
