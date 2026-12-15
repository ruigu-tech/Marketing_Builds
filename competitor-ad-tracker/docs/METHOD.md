# Method

```
last week's snapshot              this week's snapshot
        \                               /
         v                             v
      compare by ad_id:   new = this - last      stopped = last - this
                               |
                               v
      running = every ad this week, with days since started  ──>  top 5
                               |
                               v
      hook words = first sentence of each new ad, filler words removed, counted
                               |
                               v
      report: per competitor | longest running | new | stopped | hook words
```

## What each signal means

| Signal | Likely meaning | What to do |
| --- | --- | --- |
| Running 90+ days | Profitable for them | Study the angle and structure; brief your own version |
| New this week | A test | Watch it; if it's still running in 4 weeks, it's working |
| Stopped within 3 weeks | Probably failed | Note the angle; don't rush to test it |
| Same words across many new hooks | The category is converging on an angle | Either compete on it with better proof, or take the opposite angle |

## Collecting snapshots

1. In the Meta Ad Library, search each competitor's page, filtered to active ads in your country.
2. Record each ad's library ID, start date, format, first lines of text and landing URL.
3. Save one CSV per week with the same columns; keep every week.
4. Or schedule an AI agent with browser access to do steps 1 to 3 every Monday.

## Tuning

- `STOP` in `ad_tracker.py` holds the filler words ignored in hook counting. Add your category's generic words (for coffee: "coffee", "beans") to see the angle words more clearly.
- Change the top-5 limit in `compare()` for big categories.

## Running it properly

1. Track 3 to 5 direct competitors, not everyone.
2. Run it every Monday on the latest two snapshots.
3. Bring the "running longest" list and the hook words into the weekly creative meeting.
4. Keep a running doc of what each competitor has tested and stopped. After a quarter, it shows their strategy.
