# CAAS
A challenge by "**BrownieInMotion**" for understanding the value of timed sessions.

[Challenge Link](https://learn.cylabacademy.org/library/202?page=1&category=1)

![category](https://shields.io/badge/Category-Web--exploitation-blue) ![points](https://shields.io/badge/Points-200-lightgray) ![level](https://shields.io/badge/Level-Medium-yellow)

## Challenge Description
> Now presenting cowsay as a service.

> CAAS (cowsay as a service), the cowsay is a tool that we can pass messages to and cow will display them
> e.g. `cowsay "moo"`.
> the output will be like:
```
 _____
< Moo >
 -----
        \   ^__^
         \  (oo)\_______
            (__)\       )\/\
                ||----w |
                ||     ||

```


## hints
- hint1:
  >(none)

## My Solution:
1. so, there in challenge description is a link `https://caas.mars.picoctf.net/` is will say us `Make a request to the following URL to cowsay your message:
https://caas.mars.picoctf.net/cowsay/{message}`, therefore we know that a `cowsay` service is running on the server and we can send a message to it by replacing `{message}` with our own message.

2. also the Javascript file `index.js` of this page is linked to download.

3. I opened the `index.js` file and found the following code:
```javascript
const express = require('express');
const app = express();
const { exec } = require('child_process');

app.use(express.static('public'));

app.get('/cowsay/:message', (req, res) => {
  exec(`/usr/games/cowsay ${req.params.message}`, {timeout: 5000}, (error, stdout) => {
    if (error) return res.status(500).end();
    res.type('txt').send(stdout).end();
  });
});

app.listen(3000, () => {
  console.log('listening');
});
```
4. now as we can see that the server is using the `exec` function to run the `cowsay` command with the message passed in the URL. like `exec(/usr/games/cowsay ${req.params.message}, ...)`
  as we can see there our message is directly passing to the tool(cowsay) without any sanitization or validation by running `/usr/games/cowsay`, therefore we can use command injection to run our own commands on the server.

5. so at first we try to run `ls` command within the message, like `/ourmesage;ls` and BOOM! we got the output of the `ls` command, which is:
![ls](screenshots/caas1.png)
and there we found a suspicious file named `falg.txt`.

6. now we use the same payload as before to read the content of the `falg.txt` file, like `https://caas.mars.picoctf.net/cowsay/moo;cat%20falg.txt`, so there our message is `moo;cat%20falg.txt` and the `%20` between message and command is a url encoded space character, so in real its `moo;cat falg.txt`, so run the command and finally we got the flag.
![flag](screenshots/caas2.png)

<details>
<summary>Click to reveal flag</summary>

```picoCTF{moooooooooooooooooooooooooooooooooooooooooooooooooooooooooooo0o}```
</details>
