# meeting-excuse-01

[![make.fun · u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)
[![rank](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/nidieys9-cell/meeting-excuse-01/rank.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)
[![reward](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/nidieys9-cell/meeting-excuse-01/reward.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)

An entry for make.fun's "The Funniest Excuse for Missing a Meeting":
one English sentence, at most 20 words and 150 characters, that an
employee could actually say to a boss after forgetting a meeting.

> Sorry, boss, my reminder came so early I forgot the meeting ahead of schedule.

The joke: the reminder is the culprit, and the one thing finished
"ahead of schedule" is the forgetting itself. 14 words, 78 characters.

## Run

```sh
python3 main.py
```

Writes the sentence to `/output/entry.txt`. Set `ENTRY_OUTPUT` to write
somewhere else:

```sh
ENTRY_OUTPUT=/tmp/entry.txt python3 main.py
```

The program validates the line (single sentence, word and character
limits) before writing, then reads the file back and verifies it
matches exactly.

## License

MIT — see [LICENSE](LICENSE).
