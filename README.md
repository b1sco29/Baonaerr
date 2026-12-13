<p align="center"><strong>简体中文</strong>　/　<a href="README.en.md">English</a></p>

<p align="center">
  <img src="docs/baonaerr.png" width="100%" alt="报哪儿 · Baonaerr">
</p>

<p align="center"><strong>408 复习到一半，备选学校还剩一长串。到底报哪儿？</strong></p>

<p align="center">
  <a href="https://b1sco29.github.io/Baonaerr/"><strong>在线择校 ↗</strong></a>　·
  <a href="https://github.com/b1sco29/Baonaerr/releases/download/v0.1.1v01a/Baonaerr-0.1.1v01a.zip">下载离线版</a>　·
  <a href="https://github.com/b1sco29/Baonaerr/releases/tag/v0.1.1v01a">0.1.1v01a 更新日志</a>
</p>

报哪儿帮你从考研招生目录里挑出值得细看的项目。复习到一半，可以先按专业、初试科目、城市和预算缩小范围。等有了估分，再回来看看这几所学校往年招到了多少分。

<table>
  <tr>
    <th width="33%">晴蓝 · 填问卷</th>
    <th width="33%">陶橙 · 看推荐</th>
    <th width="33%">夜间 · 试估分</th>
  </tr>
  <tr>
    <td><img src="docs/quiz.png" width="100%" alt="问卷中的本科院校选项"></td>
    <td><img src="docs/recommendations.png" width="100%" alt="深圳大学的推荐卡片与估分入口"></td>
    <td><img src="docs/scores.png" width="100%" alt="四科估分合计 350 分"></td>
  </tr>
</table>

## 350 分，够得着中科院计算所吗？

假设报考的是 **081200 计算机科学与技术**，政治、英语一、数学一和 408 分别估了 65、65、110、110 分。把这份成绩放到计算所 2026 年的记录里，可以读出两个数字。

| 对照项 | 当年分数 | 你的估分差 |
| :--- | ---: | ---: |
| 复试总分线 | 310 | **+40** |
| 拟录取初试中位数 | 362 | **−12** |

四门单科都过了当年的线。再看拟录取名单，350 分还差 12 分才到这批人的中位数。换个年份、换个院系，答案可能就变了。

<p align="center"><img src="docs/score-example.png" width="674" alt="计算所 2026 年示例，含复试线、初试中位数、样本人数和数据来源"></p>

上图的中位数按公示合并口径统计。点开年份下方的原始公告，可以继续核对专业、科目组合和统计范围。[查看完整的跨年对照图](docs/baonaerr-preview.png)

## 从哪里开始

1. **填 22 道题。** 试试在专业框输入 `081200`，从下拉菜单里选中专业。页面会识别学硕或专硕，再让你选方向。地域、预算和换科意愿也可以逐项填写。
2. **看入选理由。** 在推荐卡片里看哪些条件匹配，展开「需向招生单位确认的条件」查漏，再点原始招生目录。想改主意，点已完成的阶段就能回去。
3. **有分数再估。** 从推荐页进入「估分择校」，选科目组合，填单科成绩。科目可比的年份会逐项对照总分线和单科线，资料齐全时还能看平均分、中位数和人数。

**离线用**　下载 ZIP，完整解压后打开 `Baonaerr/index.html`，把旁边的 `assets/` 文件夹一起保留。问卷、推荐和分数对照都能离线使用，点开学校公告时需要联网。

**换个颜色**　右上角可以切换晴蓝、陶橙和夜间。浏览器会记住主题和「减少动效」设置。答案只留在当前页面，刷新前可在推荐页选择「打印或保存为 PDF」。[查看桌面问卷](docs/questionnaire.png)

## 能查到哪些数据？

| 数据 | 当前代码收录范围 |
| :--- | :--- |
| 院校与专业 | 936 个招生单位、775 条硕士专业条目、19 条研究方向样本 |
| 2027 招生目录 | 109 个招生单位，2,439 个项目组，涉及 601 个专业代码 |
| 2024–2026 专业数据 | 5 所学校，含国科大 136 个有复试线的培养单位。共 1,813 条复试线和 5 条专项线 |
| 校级分数线公告 | 34 所自划线院校，103 条公告 |
| 校徽、所徽和单位标识 | 934 个招生单位、另有 139 个国科大培养单位可显示标识。部分用上级或依托单位的标识，少数用官网名称字样 |

**排除哪一档，就只去掉哪一档。** 同时排除「其他 985」和「其他双一流院校」，仍能保留非 985 的 211 和 C9。国科大、军校等各自单列。每一行都列出了院校库和当年目录各有多少家单位。

**到底在哪儿读？** 以中国地质大学（北京）为例，2027 年的 081200 在雄安，会计专硕则要看学习方式。2,439 个项目组中，767 个有明确的培养城市安排，255 个有部分或附条件的安排，1,417 个仅有参考地址。明确的培养城市用于排除，分段培养会逐段核对。单位联系地只影响排序。点击地点就能查看出处。

招生数据整理于 **2026 年 12 月 12 日**，单位标识更新于 **12 月 13 日**。不同学校的资料完整度有差异。「暂无记录」表示当前数据里缺这一项。名单成绩以汇总形式保存，口径和出处见 `sources` 与 `source_files`。

主要来源为各招生单位官网和研招网。[院校库](https://yz.chsi.com.cn/sch/) · [专业库](https://yz.chsi.com.cn/zyk/) · [自划线院校公告](https://yz.chsi.com.cn/kyzx/fsfsx34)

<details>
<summary><strong>数据文件与图片来源</strong></summary>

| 文件 | 内容 |
| --- | --- |
| [emblems.json](data/emblems.json) | 招生代码、标识归属、图片出处和缺图记录。图片在 [assets/emblems](assets/emblems/) 中。 |
| [institution-profiles.json](data/institution-profiles.json) | 问卷分类、名单身份、单位联系地、2027 年培养地点和来源 |
| [chsi-institutions.json](data/chsi-institutions.json) | 院校库 |
| [chsi-masters-majors.json](data/chsi-masters-majors.json) | 学硕和专硕专业库 |
| [chsi-research-directions-sample.json](data/chsi-research-directions-sample.json) | 研究方向样本 |
| [admissions-2027-programs.json](data/admissions-2027-programs.json) | 已整理的 2027 年招生目录 |
| [admissions-2027-coverage.json](data/admissions-2027-coverage.json) | 院校、培养单位的采集状态和公告入口 |
| [admissions-history-2024-2026.json](data/admissions-history-2024-2026.json) | 历年分数线、成绩统计和校级公告索引 |
| [data/pilot/](data/pilot/) | [早期试算页面](examples/)使用的汇总数据 |

</details>

<details>
<summary><strong>更新数据与部署 GitHub Pages</strong></summary>

修改 `data/` 后，在仓库根目录用 Python 3 依次执行下面两条命令。

```bash
python scripts/embed-majors.py
python scripts/embed-admissions.py
```

提交更新后的 JSON 和 `index.html`。更新标识时一起提交 `assets/emblems/` 中的图片。部署时把 `index.html`、`.nojekyll` 和 `assets/` 放在仓库根目录，在 **Settings → Pages** 选择 **Deploy from a branch → main → /(root)** 并保存。[GitHub Pages 部署说明](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)

</details>

## 名字怎么来的

出去旅行，总得先想想去哪儿。考研也是人生里的一段路，目的地是你想去读研的那所学校。哪座城市愿意待上几年，哪个专业想接着学，初试那几门课准备得怎么样，都是挑目的地时要盘算的事。

考完一估分，问题就变成了「我这分能报哪儿啊？」所以起名时也顺手 neta 了一下「去哪儿」。旅行问去哪儿，考研问报哪儿。英文名写作 **Baonaerr**，两个 `r`，给「儿」多留一点尾音。

*byGPT*

<p align="center"><a href="https://b1sco29.github.io/Baonaerr/">去看看我能报哪儿 →</a>　·　<a href="README.en.md">English</a></p>
