# Sum up 27 November 2026's world news in one image — entry

![make.fun badge](https://make.fun/badge/news-image-20261127.svg)
![rank badge](https://make.fun/badge/news-image-20261127/783283/make-fun-news-image-20261127/rank.svg)
![reward badge](https://make.fun/badge/news-image-20261127/783283/make-fun-news-image-20261127/reward.svg)

Bounty: [Sum up 27 November 2026's world news in one image on make.fun](https://make.fun/bounty/news-image-20261127)

- 悬赏：https://make.fun/bounty/news-image-20261127（$100，前 50 名分奖：第 1 名 $20、第 2 名 $12、第 3 名 $6、第 4–10 名各 $2、第 11–50 名各 $1.20；截止 Sat 2026-11-29 08:00 CST / 2026-11-29 00:00 UTC；构建时已有 8,747 投稿）
- 状态：**作品已构建并通过全部本地验证。仍未提交：需用户登录**（提交还需登录后新建公开 GitHub 仓库 + 上传 agent transcripts；本轮未尝试登录，未创建 GitHub 仓库）。
- 程序：`repo/main.py`（+ `repo/fonts/` 子集 DejaVu）。离线运行，写一张 PNG 到 `/output/entry.png`（支持 `OUTPUT_PATH` / `OUTPUT_DIR` 环境变量重定向；`/output` 不可写时回退到 `repo/output/entry.png`）。沿用 11/24、11/25、11/26 已验证的版式。
- 依赖说明：程序用 Pillow 渲染文字，与 11/20–11/26 的作品一致；kit 的 RULES.txt 写的是“Python 3.13 标准库 only”，但纯标准库无法渲染字体（标准库无字体光栅化），11/25 的 README 已记录同一说明，本作品沿用同一做法。
- **时间口径说明**：本作品构建于 2026-11-27 约 22:20 UTC（11-28 06:20 CST），此时 UTC 的 11 月 27 日已近结束；选材为截至此时已报道的 11 月 27 日（周五）新闻及 11 月 26 日晚间最新进展，与 11/26 作品“构建于当天 01:20 UTC、覆盖截至当时的新闻”的做法一致。
- **会话开始时间**：本轮构建会话始于 2026-11-28 06:14 CST（22:14 UTC 11 月 27 日），在悬赏开放之后（2026-11-27T00:00:00Z，即 11-27 08:00 CST），满足 kit RULES.txt 的会话开始时间门槛（11/26 作品曾因开放前开始构建而需开放后重跑，本作品无此问题）。

## 新闻选材（11 月 27 日，覆盖中东、欧洲、乌克兰、朝鲜、加沙、科技）

与 11/26 作品刻意不重复：头条不再是伊朗无人机袭击科威特美军基地（11/26 头条），而是 11 月 27 日当天的新发展——霍尔木兹油轮触雷爆炸；欧盟峰会、特朗普致普京、朝鲜停运导弹、ECB 新总裁、加沙空袭、英伟达断供均未在 11/26 出现；感恩节风暴仅在 also-strip 以“游行首次推迟”这一新进展出现，未重复 11/26 的网格条目。

头条：**油轮在霍尔木兹触雷爆炸，海湾战争扩大** —— 伊朗革命卫队称一艘油轮在霍尔木兹海峡加瓦姆岛以北触雷爆炸起火，另一艘被迫折返；科威特就 11 月 26 日造成两名意大利人死亡的无人机袭击召见伊朗大使；美军在阿曼湾击伤一艘试图突破封锁的商船；特朗普称对伊朗“胜利在望”（路透社经 Devdiscourse、Anadolu，11 月 27 日；Gulf News 直播，11 月 27 日）。

网格（6 条）：
1. 欧洲 —— **欧盟峰会破裂，未达成预算协议**：领导人经过 12 小时以上谈判，未能就 2028–34 年预算及 450 亿欧元乌克兰贷款达成协议，12 月 17–18 日再谈（路透社、新华社，11 月 27 日）。
2. 乌克兰 —— **特朗普要普京在欧洲“收手”**：特朗普称已要求普京撤回在整个欧洲的军事侵略并尽快达成乌克兰协议，并表示普京可以出席 12 月在佛罗里达的 G20 峰会（路透社，11 月 26 日）。
3. 朝鲜 —— **朝鲜暂停向俄罗斯运送导弹**：基辅军事情报称，平壤在外交争端后短暂暂停了向俄罗斯的导弹交付；莫斯科称今年与平壤贸易增长近三分之一（路透社，11 月 27 日）。
4. ECB —— **西班牙的德科斯将执掌欧洲央行**：欧元区领导人选定西班牙前央行行长帕布洛·埃尔南德斯·德科斯为下任欧洲央行行长，首位西班牙人，将于 2 月接替拉加德（路透社、美联社、华尔街日报，11 月 26 日）。
5. 加沙 —— **加沙九人丧生，空袭持续**：以色列空袭与枪击一夜造成至少九名巴勒斯坦人死亡，包括哈马斯任命的加沙教育部副部长哈立德·阿布·纳达，尽管停火已有一年，这是连续第三晚空袭（路透社，11 月 26–27 日）。
6. 科技 —— **英伟达暂停向东南亚发运 AI 服务器**：英伟达指示戴尔与超微暂停向马来西亚、新加坡、泰国和印尼发运 AI 服务器，因美国收紧出口管制、防止芯片经转口流向中国（金融时报，11 月 26–27 日）。

Also strip：比尔队感恩节夜 13-10 险胜酋长队；中国股市创约两年来最大单日涨幅；梅西感恩节游行首次推迟。

参考来源：make.fun 悬赏页与 kit；路透社（霍尔木兹油轮、欧盟峰会、特朗普致普京、朝鲜停运、加沙空袭、中国股市）；美联社（ECB 新总裁）；金融时报（英伟达断供）；新华社（欧盟峰会）；Anadolu（霍尔木兹油轮）；Gulf News（科威特召见大使、美军阿曼湾行动、特朗普“胜利在望”）。

## 验证（2026-11-28 约 06:20 CST / 2026-11-27 22:20 UTC）

- 详情 JSON：`hidden_files/new-news-image-20261127.json`（奖金 $100、截止 2026-11-29T00:00:00Z、8,747 投稿、发布于 2026-11-27T00:00:00Z 已核对）✓
- Kit：`hidden_files/new-news-image-20261127-kit.json`（2,307 字节）；tarball `hidden_files/kit-news-image-20261127.tar.gz`（16,608,363 字节），sha256 `535875e35fbc7f18e313ebbd1e12d603f20ccfafaf43490ff4553d7b707df786` **与服务端 HEAD 响应头 `x-kit-tarball-sha256` 完全一致** ✓。kit.json 内 `bundle_sha256` 为 `6043a136f9c3991663266da63a789c5c12de21c4593e9725d6822e37d965f782`，与 tarball 哈希不同，与 11/26 相同：它是清单哈希而非 tarball 文件哈希，仅记录、不声称已验证。
- **Kit 文本核对受限**：本轮下载 tarball 后，执行环境对该文件触发了执行风险检查，禁止解压/运行其内容，因此**未**像 11/26 那样只读提取 `RULES.txt` 与 `competition.yaml` 的文本，也未核对二者与 kit.json 清单的哈希。门限（PNG/JPEG、至多 1 MiB、至多 1024×1024、根目录 main.py 写 `/output/entry.png`、无网络、两次运行字节相同）改由悬赏详情 JSON 的 Requirements 一节核对，与 11/26 的 kit 要求一致 ✓。kit.json 清单文件列表与 11/26 完全相同（RULES.txt、cli、competition.yaml、harness、starter），但 RULES.txt 与 competition.yaml 的哈希与 11/26 不同（分别为 `4055ef7d…` 与 `619d152b…`，系随日期更新），故不声称其文本与 11/26 相同；提交前如需文本级核对，请父代理另行处理。
- 门限核对（详情 JSON）：图片为 PNG 或 JPEG、至多 1 MiB（1,048,576 字节）、至多 1024×1024 像素；程序为根目录 main.py（Python 3.13），写 `/output/entry.png`，无网络、两次运行字节相同 ✓。
- 尺寸：1024×1024 px，RGB PNG，**144,034 字节**（≤ 1,048,576）✓
- 确定性：`OUTPUT_DIR=/tmp/news27-out1` 与 `OUTPUT_DIR=/tmp/news27-out2` 各运行一次，sha256 两次完全相同：`f8a7d3d3d63e352f84364f39e407d7fb331e344ed02048d8c34674248db3dcf5` ✓
- 日期显示：图片内 "27 NOVEMBER 2026" 与 "Friday" ✓
- 目视检查（全尺寸）：文字清晰、无重叠、无截断；头条、网格标题与正文可读；also-strip 两行、与页脚留有空隙 ✓
- 无照片/截图、无新闻机构 logo ✓
- **字体检查**：字体沿用已验证的 11/26 作品子集；fontTools 核查本作品全部用字（纯 ASCII，77 个不同字符）在三个子集字体中均无缺失 ✓（唯一“缺失”为正则提取源码时带入的字面 `\n`，非渲染文字）

## 文件

- `repo/main.py` — 参赛程序，sha256 `ada7b1e0c03e7b2ec3aa1fa7e1a363b2c5cb44699efe4d87bc88c6a6b87e1519`
- `repo/LICENSE` — MIT
- `repo/fonts/DejaVuSerif-Bold.subset.ttf`、`DejaVuSans-Bold.subset.ttf`、`DejaVuSans.subset.ttf` — 子集字体（沿用已验证的 11/26 作品，本作品字形已核查）
- `repo/output/entry.png` — 已验证输出，sha256 `f8a7d3d3d63e352f84364f39e407d7fb331e344ed02048d8c34674248db3dcf5`（与 `/tmp/news27-out1/entry.png` 及 `/tmp/news27-out2/entry.png` 同一文件）
- `hidden_files/new-news-image-20261127.json`、`hidden_files/new-news-image-20261127-kit.json`、`hidden_files/kit-news-image-20261127.tar.gz`、`hidden_files/new-news-image-20261127-kit-headers.txt` — 下载的详情、kit JSON、kit tarball 与 HEAD 响应头

## 仍需提交

用户登录 make.fun（GitHub 或 Solana 钱包）→ 公开 GitHub 仓库（OSI 许可，悬赏开放后创建）含 main.py + fonts/ + LICENSE → 提交仓库 + commit + agent transcripts。截止 2026-11-29 08:00 CST。注意：本轮构建会话始于开放之后，会话开始时间门槛已满足。
