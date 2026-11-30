# The World on One Page — Sunday 29 November 2026 (v2)

[![make.fun bounty](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/airdropfinderind-cloud/news-image-20261129-rizmasol-v2/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/airdropfinderind-cloud/news-image-20261129-rizmasol-v2/reward.svg)](https://make.fun/bounty/news-image-20261129)

One image that sums up Sunday 29 November 2026: **36 stories, 7 regions, 13 fields**, from Spain's election night to a spacecraft coming home. All text in the image is English. Built for the make.fun bounty "Sum up 29 November's world news in one image" ($100, top 50 paid). Entry account: @rizmasol.

![entry.png](entry.png)

## The image

- **Hero — Spain decides.** PP wins 132 seats (32.53%), PSOE 116 (28.87%), Vox 52 (16.10%, +19 from 33 in 2023), UPN 2. Right bloc PP+Vox+UPN = **186 of 350**, past the 176 majority. Provisional count, 99.99% counted (Interior Ministry, via Le Monde / Reuters). Sanchez concedes after 8 years; Vox enters national government for the first time since 1975.
- **Leads.** US downs an IRGC mine-laying drone in Hormuz (CENTCOM action confirmed; the IRGC's claim that 3 tankers were hit is labelled CLAIM, not confirmed); Kyiv warns of a big Russian grid attack; China's Shenzhou-23 heads home.
- **6 medium stories + 26 more in "ALSO ON SUNDAY"**, a day-in-numbers strip (186 / 52 / 40-34 / 6,025 / 190 / 11), a UTC timeline, and a world map with the 10 pictured stories pinned on land.
- **How sure.** Every pictured story carries a badge: OFFICIAL / CONFIRMED / REPORTED / CLAIM, with its source and UTC time named on the image.

## Files

| File | What it is |
| --- | --- |
| `entry.png` | The image: PNG, 1024x1024, 177,439 bytes, sha256 `524c6ebefa47807731d085fc8bfeda3e9aff3581e3f3d7aa218ffa84f0a37b0b` |
| `main.py` | The entry program (copy-only, stdlib only): copies `entry.png` to the output directory |
| `draw.py` | The builder that drew `entry.png` from scratch (Pillow + DejaVu, all art code-drawn) |
| `SOURCES.md` | Per-story sources and the excluded-stories list |
| `NEWS-LOCK-v2.md` | The 36 locked stories, with UTC times, sources and badges (in the build folder) |

## Build & verify

```sh
python3 draw.py                    # writes entry.png (deterministic: same sha256 every run)
python3 main.py                    # copies entry.png to the output directory
```

## v2 vs v1

v1 (17 stories, dev 98.1002%, live #469/16,405) is replaced by v2: 36 stories, Spain as hero, all-English text, the Hormuz claim corrected, and a map + numbers strip + timeline added.

## License

MIT — see [LICENSE](LICENSE).
