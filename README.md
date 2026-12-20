# Wi-Fi Hostage Negotiations

![make.fun bounty](https://make.fun/badge/u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8.svg)
![rank](https://make.fun/badge/u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8/amjoice/wifi-hostage-negotiations/rank.svg)
![reward](https://make.fun/badge/u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8/amjoice/wifi-hostage-negotiations/reward.svg)

Entry for the make.fun bounty [Wi-Fi Dies, One Sentence: The Funny Backup Plan](https://make.fun/bounty/u-quiet-pika-28-9142-wi-fi-dies-one-sentence-the-ae9686d8).

`main.py` (Python 3.13, standard library only) writes one funny sentence —
the backup plan for when the Wi-Fi dies completely — to
`/output/entry.txt` (`MAKEFUN_OUTPUT_DIR` when set):

> When the Wi-Fi dies, I start hostage negotiations with the router,
> offering snacks, a sincere apology, and sixty unplugged seconds
> to think about what it's done.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 -P -s main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
