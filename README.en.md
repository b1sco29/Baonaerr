<p align="center"><a href="README.md">简体中文</a>　/　<strong>English</strong></p>

<p align="center">
  <img src="docs/baonaerr.png" width="100%" alt="报哪儿 · Baonaerr">
</p>

<p align="center"><strong>Which graduate programs fit your plans and your exam scores?</strong></p>

<p align="center">
  <a href="https://b1sco29.github.io/Baonaerr/"><strong>Try Baonaerr ↗</strong></a>　·
  <a href="https://github.com/b1sco29/Baonaerr/releases/download/v0.1.1v01a/Baonaerr-0.1.1v01a.zip">Download the offline ZIP</a>　·
  <a href="https://github.com/b1sco29/Baonaerr/releases/tag/v0.1.1v01a">What’s new in 0.1.1v01a</a>
</p>

Baonaerr helps applicants to master’s programs in China build a shortlist. Start with your intended field, exam subjects, preferred cities and budget. Once you have an estimated score, compare it with historical cutoffs and the scores of provisionally admitted students.

The app and the source documents are in Chinese. This guide includes the Chinese labels you’ll see along the way.

<table>
  <tr>
    <th width="33%">Choose preferences</th>
    <th width="33%">Review matches</th>
    <th width="33%">Enter scores</th>
  </tr>
  <tr>
    <td><img src="docs/quiz.png" width="100%" alt="Questionnaire in blue"></td>
    <td><img src="docs/recommendations.png" width="100%" alt="Recommended programs in terracotta"></td>
    <td><img src="docs/scores.png" width="100%" alt="Score estimator in dark mode"></td>
  </tr>
</table>

## How would 350 points have compared?

Take **Computer Science and Technology (081200)** at the Institute of Computing Technology, Chinese Academy of Sciences. Suppose you expect 65 in Politics, 65 in English I, 110 in Mathematics I and 110 in the national computer science exam (408). Here’s how that total compares with the institute’s 2026 figures.

| Benchmark | Points | Difference from 350 |
| :--- | ---: | ---: |
| Minimum total to reach the second round | 310 | **+40** |
| Median written exam score among provisional admits | 362 | **−12** |

All four subjects cleared their individual cutoffs. The same 350 points placed this applicant 12 points below the median for the published cohort.

<p align="center"><img src="docs/score-example.png" width="674" alt="2026 scores for the Institute of Computing Technology, including cutoffs, medians, sample sizes and sources"></p>

The median uses the combined group in the published list. Open the links under each year to check which programs and applicants the figures cover. [Compare multiple years](docs/baonaerr-preview.png)

## Try it

1. **Answer 22 questions.** Enter a program code such as `081200` and choose a result. The app identifies the degree track, academic (学硕) or professional (专硕). Pick a specialization where available, then set preferences for location, tuition and exam subjects.
2. **Read the shortlist (你的择校推荐).** Each card explains the match. Expand 需向招生单位确认的条件 to see which details you should verify with the institution. Follow 查看招生目录来源 to open its original listing. Select a completed stage to edit your answers.
3. **Compare scores (估分择校).** From the recommendations page, select your exam combination and enter each score. The app checks both the overall and subject cutoffs for comparable years. Where available, it also shows means, medians and sample sizes.

**Offline use**　Download and extract the ZIP, then open `Baonaerr/index.html` with the `assets/` folder alongside it. The questionnaire, matching and score comparisons work offline. External notices require an internet connection.

**Appearance and privacy**　Choose blue, terracotta or night mode in the upper right. The browser remembers your theme and reduced-motion setting. Answers clear on refresh. To keep a copy, choose 打印或保存为 PDF on the results page. [View the desktop questionnaire](docs/questionnaire.png)

## Data coverage

| Dataset | Current checkout |
| :--- | :--- |
| Directory | 936 admitting institutions, 775 master’s program entries and 19 sample research areas |
| 2027 admissions catalog | 2,439 program groups across 601 program codes at 109 admitting institutions |
| 2024–2026 program history | 5 universities, including 136 units of the University of Chinese Academy of Sciences (UCAS) with recorded cutoffs. 1,813 cutoff records and 5 special-track cutoffs |
| University notices | 103 notices from 34 universities that set their own cutoffs |
| Emblems and wordmarks | 934 admitting institutions plus 139 UCAS units. Some use a parent or host institution’s mark or official lettering |

**How filters work.** Each institution has one category. Excluding “other 985” and “other Double First-Class” keeps the 211-only group and C9. UCAS and military institutions have their own categories. The questionnaire shows the number of institutions in the directory and in the current catalog for each category.

**Where you’ll study.** Of 2,439 groups, 767 have a city-level arrangement, 255 have partial or conditional information, and 1,417 have a reference address only. City exclusions use explicit study locations, including required stages. A contact address can affect ranking. Click a location to check the source.

Admissions data was compiled on **December 12, 2026**. Emblems were updated on **December 13, 2026**. Coverage varies by program and year. 暂无记录 means a record is unavailable. Applicant scores are stored as aggregates. See `sources` and `source_files` for the underlying notices and scope.

Sources include institutional websites and the national graduate admissions portal. [Institutions](https://yz.chsi.com.cn/sch/) · [Programs](https://yz.chsi.com.cn/zyk/) · [Cutoff notices](https://yz.chsi.com.cn/kyzx/fsfsx34)

<details>
<summary><strong>Data files and image credits</strong></summary>

| File | Contents |
| :--- | :--- |
| [emblems.json](data/emblems.json) | Institution codes, mark owners, image sources and missing entries. [Image files](assets/emblems/) |
| [institution-profiles.json](data/institution-profiles.json) | Exclusive questionnaire categories, institution and UCAS contact cities, and location evidence for the 2027 catalog |
| [chsi-institutions.json](data/chsi-institutions.json) | Institution directory |
| [chsi-masters-majors.json](data/chsi-masters-majors.json) | Academic and professional master’s programs |
| [chsi-research-directions-sample.json](data/chsi-research-directions-sample.json) | Sample research areas |
| [admissions-2027-programs.json](data/admissions-2027-programs.json) | 2027 program listings |
| [admissions-2027-coverage.json](data/admissions-2027-coverage.json) | Collection status and links to notices |
| [admissions-history-2024-2026.json](data/admissions-history-2024-2026.json) | Cutoffs, score summaries and university notices |
| [data/pilot/](data/pilot/) | Sample data for the [early prototypes](examples/) |

</details>

<details>
<summary><strong>Refresh data and deploy to GitHub Pages</strong></summary>

After editing files in `data/`, run these commands from the repository root with Python 3.

```bash
python scripts/embed-majors.py
python scripts/embed-admissions.py
```

Commit the updated JSON files and `index.html` together. Include changed files in `assets/emblems/` when updating the marks. Keep `index.html`, `.nojekyll` and `assets/` at the repository root. Under **Settings → Pages**, choose **Deploy from a branch → main → /(root)** and save. [GitHub Pages setup](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)

</details>

## Why “Baonaerr”?

Before a trip, you ask *qù nǎr?* (去哪儿), “Where should I go?” On the road to graduate school, the question becomes *bào nǎr?* (报哪儿), “Where should I apply?”

The name is a nod to the Chinese travel site Qunar. A few years in a city, a field you want to explore and a stack of exam papers all go into choosing your destination. The second **r** gives that final 儿 sound a little extra room.

*byGPT*

<p align="center"><a href="https://b1sco29.github.io/Baonaerr/">Build your shortlist →</a>　·　<a href="README.md">简体中文</a></p>
