# 报哪儿 · Baonaerr

> 408 复习到一半，备选学校还剩一长串。

报哪儿是个考研择校小工具。还在备考，可以按专业、考试科目、地区和预算挑学校。手里有估分，再翻一翻这些学校往年的复试线和录取成绩。

[在线使用](https://b1sco29.github.io/Baonaerr/) · [下载离线版](https://github.com/b1sco29/Baonaerr/releases)

![晴蓝主题下的报哪儿问卷](docs/questionnaire.png)

## 0.1.1 里有什么新鲜的

右上角的三个圆点可以换色。白天用晴蓝，傍晚试试陶橙，熄灯以后还有夜间。旁边的「减少动效」能关掉换题和切换页面的动画。浏览器会记住外观偏好，问卷答案在刷新时清空。

推荐页和估分页给学校、研究所配上了标识。填估分时，分数条会跟着每一科的输入移动。点「对照历年成绩」，可以在同一条标尺上看自己的位置、复试线和拟录取初试中位数。

## 名字怎么来的

出去旅行，总得先想想去哪儿。考研也是人生里的一段路，目的地是你想去读研的那所学校。哪座城市愿意待上几年，哪个专业想接着学，初试那几门课准备得怎么样，都是挑目的地时要盘算的事。

考完一估分，问题就变成了「我这分能报哪儿啊？」所以起名时也顺手 neta 了一下「去哪儿」。旅行问去哪儿，考研问报哪儿。英文名写作 **Baonaerr**，两个 `r`，给「儿」多留一点尾音。

*byGPT*

## 怎么用

下载完整压缩包，解压后用浏览器打开文件夹里的网页。请把同目录下的 assets 文件夹一起保留。答题和算分差都能离线用，看学校的公告原文时再联网。[index.html](index.html)

1. **先填问卷。** 22 道题里可以选学硕或专硕、目标专业、能接受的地区和学费。
2. **再看推荐。** 候选项目会列出哪些条件对得上、哪些信息还缺。初试科目和你正在准备的不同，也会标出来。
3. **有估分就接着比。** 从推荐页进入「估分择校」，填上各科估分。科目一致的年份可以看总分和单科有没有过线，也能看自己和拟录取初试中位数差多少。

![中科院计算所历年分数对照，示例估分 350 分](docs/baonaerr-preview.png)

图里填了 350 分。以中科院计算所 2026 年的计算机科学与技术为例，350 比当年复试总分线高 40 分，比拟录取初试中位数低 12 分。两组数字一起看，更容易判断这所学校值不值得继续研究。

## 数据收录到哪了

| 数据 | 当前覆盖 |
| --- | --- |
| 院校和专业 | 936 个招生单位、775 条硕士专业条目，另有 19 条研究方向样本 |
| 院校标识 | 936 个招生单位中有 934 个可显示，另有 139 个国科大培养单位。部分使用上级或依托单位的标识，另有 4 所使用官网校名。 |
| 2027 年招生目录 | 推荐页可查 2,431 个项目组，涉及 601 个专业代码 |
| 2024–2026 年专业历史数据 | 目前覆盖 5 所学校，其中包括国科大 136 个有复试线的培养单位。共收录 1,813 条复试线和 5 条专项线 |
| 2024–2026 年校级公告 | 34 所自划线院校，可从估分页打开原文 |

招生数据整理于 **2026 年 12 月 12 日**，单位标识更新于 **2026 年 12 月 13 日**。拿得到名单成绩的年份，页面会分别列出入围初试、拟录取初试和拟录取复试的平均分、中位数和人数。资料还没收录的项目会显示「暂无记录」。名单成绩以汇总形式保存，具体口径和出处见 `sources` 和 `source_files`。[历史数据](data/admissions-history-2024-2026.json)

主要来源为研招网和各招生单位官网。[院校库](https://yz.chsi.com.cn/sch/) · [专业库](https://yz.chsi.com.cn/zyk/) · [自划线院校公告](https://yz.chsi.com.cn/kyzx/fsfsx34)

<details>
<summary>查看数据文件</summary>

| 文件 | 内容 |
| --- | --- |
| [emblems.json](data/emblems.json) | 招生代码、标识归属、图片出处和缺图记录。图片在 [assets/emblems](assets/emblems/) 中。 |
| [chsi-institutions.json](data/chsi-institutions.json) | 院校库 |
| [chsi-masters-majors.json](data/chsi-masters-majors.json) | 学硕和专硕专业库 |
| [chsi-research-directions-sample.json](data/chsi-research-directions-sample.json) | 研究方向样本 |
| [admissions-2027-programs.json](data/admissions-2027-programs.json) | 已整理的 2027 年招生目录 |
| [admissions-2027-coverage.json](data/admissions-2027-coverage.json) | 院校、培养单位的采集状态和公告入口 |
| [admissions-history-2024-2026.json](data/admissions-history-2024-2026.json) | 历年分数线、成绩统计和校级公告索引 |
| [data/pilot/](data/pilot/) | [早期试算页面](examples/)使用的汇总数据 |

</details>

## 部署到 GitHub Pages

1. 把文件夹里的内容上传到仓库根目录，`index.html` 和 `.nojekyll` 都放在这一层。
2. 在仓库打开 **Settings → Pages**，选择 **Deploy from a branch**。
3. 选默认分支（通常是 `main`）和 **/(root)**，保存后打开 Pages 给出的网址。[官方部署说明](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)

## 更新数据

修改 `data/` 下的 JSON 后，在仓库根目录用 Python 3 跑下面两条命令，把新数据写回网页。提交时把 JSON 和 `index.html` 一起带上。更新校徽或所徽时，也要提交对应的 `assets/emblems/` 图片。

```bash
python scripts/embed-majors.py
python scripts/embed-admissions.py
```
