<!-- A short and clear picoCTF challenge writeup for "Old Sessions" challenge. -->
# picoCTF 2024 - Old Sessions Writeup
A challenge by "**David Gaviria**" for understanding the value of timed sessions.
[Challenge Link](https://learn.cylabacademy.org/library/739?page=1&category=1)
![category](https://shields.io/badge/Category-Web-blue) ![points](https://shields.io/badge/Points-100-lightgray) ![level](https://shields.io/badge/Level-Easy-green)

## Challenge Description
> Proper session timeout controls are critical for securing user accounts. If a user logs in on a public or shared computer but doesn’t explicitly log out (instead simply closing the browser tab), and session expiration dates are misconfigured, the session may remain active indefinitely.

> This then allows an attacker using the same browser later to access the user’s account without needing credentials, exploiting the fact that sessions never expire and remain authenticated.

## hints
- hint1:
  >Do you know how to use the web inspector?

- hint2:
    > Where are cookies stored?

## Solution:
1. Open the challenge link and register an account for the challenge.
2. login to your account and there in comments someone by name of `mary_jones_8992` commented ` Hey I found a strange page at /sessions`, means the mary located a directory named `sessions` in servers root
3. add `/sessions` at end of challenge url e.g. `http://dolphin-cove.picoctf.net:57145/sessions`
4. now there we can see the session for admin and copy the session id

![sessions](./screenshoots/sessions.png)

5. open the browser's web inspector and go to `Storage` tab then cookies and there we can see the a session named `session`
6. then doubble click on the session's value to edit it, select all and paste the new one (from admin).
7. now by refreshing the page the flag will be revealed.

<details>
<summary>Click to reveal flag</summary>

```picoCTF{s3t_s3ss10n_3xp1rat10n5_10f20509}```
</details>
