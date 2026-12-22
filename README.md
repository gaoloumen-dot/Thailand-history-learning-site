# 泰国历史时光机 · Thailand History Time Machine

一张可以拖动时间轴的泰国历史交互地图。从史前到今天，看泰国与中南半岛各王朝（扶南、堕罗钵底、真腊与吴哥、素可泰、兰纳、阿瑜陀耶、吞武里、曼谷王朝，以及缅甸、老挝、柬埔寨、越南、马来半岛诸政权）如何兴起、扩张和衰落，地图上同时标出都城、大事件和世界遗产。

做这个项目是为了自己学泰国史，也希望能分享给更多想了解泰国历史文化的人。

> **在线访问**：开启 GitHub Pages 后地址为 https://gaoloumen-dot.github.io/Thailand-history-learning-site/

## 功能

- **时间轴**：拖动滑块或点「▶ 播放」，从公元前 2000 年走到 2026 年，共 18 个时期；部分时期内还分若干阶段（如阿瑜陀耶扩张、曼谷王朝前期）。关键年份在时间轴上有标记，拖动时会自动吸附。
- **王朝版图**：每个时期显示各政权的势力范围，图例可悬停高亮、点击聚焦。
- **前朝残影**：用虚线显示上一个时期的边界，一眼看出版图的伸缩。
- **在位君主与佛历**：显示当前年份各国在位的君主，并换算泰国佛历（佛历 = 公历 + 543）。
- **城市卡片**：16 座历史名城（阿瑜陀耶、素可泰、清迈、吴哥、曼谷等）的变迁故事，附中文史籍引文（《明史》《新元史》等）和资料出处。
- **世界遗产与大事件**：地图上标出泰国及邻国的世界遗产和重要事件，点击查看介绍和出处。
- **文化与语言**：把泰国分为北部兰纳、东北伊森、中部暹罗、南部、极南三府马来穆斯林五个文化区，介绍各区的语言、文字和文化特色；另有 24 个文化里程碑（语言、文字、宗教、饮食、文化，从班清稻作到现代），可按「文化时间线」浏览，有争议的说法会注明，并附出处。
- **十王大事**：曼谷王朝（却克里王朝）拉玛一世到拉玛十世，每位国王一张在位卡片，重大事件同时标在地图和时间轴上。
- **生活与文化专题**：节庆与信仰、佛像与建筑怎么看、普通人的历史、文学与表演、贸易与物产、同一件事各国怎么说、跟着历史去旅行，以及历史泰语小词典（寺、城、爵衔等常见词）。
- **读者纠错**：每张卡片底部都有纠错链接，会在本仓库的 [Issues](https://github.com/gaoloumen-dot/Thailand-history-learning-site/issues) 里打开一条预填好的反馈。
- **早期君主**：曼谷王朝以前（素可泰、阿瑜陀耶、吞武里等）的国王也有在位卡片。
- **战争路线与迁都动画**：在地图上画出主要战役的行军路线，并用动画演示历代都城的迁移。
- **同期对照**：拖动时间轴时，显示同一时期中国和世界发生了什么。
- **学习路线**：按时期循序学习，每个王朝附一套小测验。
- **中泰双语地名**：地图上的地名同时标注泰文。
- **历史人物**：32 位国王以外的重要人物，各有生平卡片，一生的大事标在地图和时间轴上；还可以跟着纳黎萱、郑信（达信）、蒙固（拉玛四世）、郑和走一遍他们的路线。
- **故事导览**：三条可自动播放的导览（阿瑜陀耶四百年、曼谷王朝的现代化、泰缅百年战争），每条 8 站。
- **中暹交往航线**：扶南遣使、宋代贸易、周达观出使真腊、明代朝贡、郑和下西洋、清代帆船与大米贸易、潮州红头船等 7 条路线。
- **地名搜索**：约 50 个古今地名，可用中文（简繁皆可）、泰文、英文搜索，例如输入「罗斛」「大城」「Lopburi」。
- **AI 问答**：用自己的话提问（如「阿瑜陀耶为什么灭亡？」），回答会结合地图上的资料，并在地图上标出相关地点。在 claude.ai 上打开时调用 Claude 作答；在 GitHub Pages 或本地打开时没有 AI，会自动改为在本站数据里按关键词检索，列出相关的事件、城市和人物。本项目不需要也不包含任何 API key。
- **地名小测验**：每轮 8 题，在地图上点出古城的位置，按得分评出「游方学徒」到「皇家史官」。
- **三语界面**：中文 / ไทย / English 切换（部分长篇说明暂只有中文或英文）。
- **可分享链接**：网址会记住当前年份和时期，例如 `index.html#y1351-ayutthaya`，复制发给朋友即可打开到同一画面。
- **手机适配**：小屏幕上时间轴固定在底部，卡片从底部弹出，可滑动关闭。

## 使用方法

整个网站只有一个页面 `index.html` 和一份数据 `geo.json`，没有需要编译的东西。

**本地打开**：浏览器出于安全限制，直接双击 `index.html` 时无法读取 `geo.json`，需要起一个本地服务器：

```bash
git clone https://github.com/gaoloumen-dot/Thailand-history-learning-site.git
cd Thailand-history-learning-site
python3 -m http.server 8000
# 然后在浏览器打开 http://localhost:8000
```

页面通过 cdnjs 加载 [d3.js 7.9](https://d3js.org/)，并使用 Google Fonts 字体，所以需要联网。

**发布到 GitHub Pages**：仓库 Settings → Pages → Source 选 “Deploy from a branch”，Branch 选 `main`、目录选 `/ (root)`，保存后一两分钟即可通过上面的地址访问。

## 项目结构

```
index.html          页面、样式、交互逻辑和全部历史文本（事件、城市、人物、导览、译文）
geo.json            各时期的版图多边形、五个文化区、海岸线、河流、湖泊、现代国界
tools/build.py      生成 geo.json 的脚本：用现代省界拼合各时期的势力范围
tools/fetch_data.sh 下载 build.py 需要的 Natural Earth 数据
docs/REFERENCES.md  参考书目、王朝年表与都城坐标、大事年表、遗产名录、史学争议
```

**重新生成地图数据**（修改了 `tools/build.py` 里的版图定义后）：

```bash
bash tools/fetch_data.sh   # 下载约 50 MB 的 Natural Earth 数据到 data/（不入库）
pip install shapely
python3 tools/build.py     # 输出 ./geo.json
```

## 关于古代版图（请务必读一下）

地图上的古代疆域是**示意图，不是精确边界**。

- 19 世纪以前的东南亚没有现代意义上的国界。各王朝是以都城为中心、层层朝贡的「曼陀罗」式势力圈，越往外控制越弱，边缘地区常常同时向几个强国称臣（见通猜·威尼差恭《Siam Mapped》）。
- 本项目为了便于观看，用现代省级行政区拼合出各时期的大致范围，所以边界会沿着今天的省界走。真实情况应当是渐变、重叠、随时变动的。
- 明确的线状国界大体从 1893 年法暹危机、1909 年英暹条约以后才出现。
- 年代以学界主流说法为准，存在争议的地方（兰甘亨碑铭真伪、「素可泰是第一个泰国王朝」、泰族起源、堕罗钵底的性质、「失地地图」等）在 [docs/REFERENCES.md](docs/REFERENCES.md) 里单独列出。

发现错误或有更好的资料，欢迎提 Issue 或 Pull Request。

## 资料来源

主要参考：

- Chris Baker & Pasuk Phongpaichit, *A History of Thailand* (4th ed., 2022)；*A History of Ayutthaya* (2017)
- David K. Wyatt, *Thailand: A Short History* (2nd ed., 2003)
- 段立生《泰国通史》（2014）
- George Coedès, *The Indianized States of Southeast Asia* (1968)
- Charles Higham, *Early Mainland Southeast Asia* (2014)
- Victor Lieberman, *Strange Parallels, Vol. 1* (2003)
- Thongchai Winichakul, *Siam Mapped* (1994)
- Jan M. Pluvier, *Historical Atlas of South-East Asia* (1995)
- *The Royal Chronicles of Ayutthaya*, tr. R. D. Cushman (2000)
- 中国史籍：《明史·暹罗传》《新元史》等；UNESCO 世界遗产名录；维基百科相关条目

完整书目、链接与数据表见 [docs/REFERENCES.md](docs/REFERENCES.md)，地图上的每张卡片也注明了出处。

地理数据：[Natural Earth](https://www.naturalearthdata.com/)（公有领域）的 1:10m 省级行政区、1:50m 国界与湖泊、1:10m 河流。

## 许可

- 代码（`index.html` 中的脚本与样式、`tools/`）：[MIT License](LICENSE)
- 历史文字与整理的数据（事件、城市、人物、导览、`docs/`）：[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.zh-hans)，转载请注明出自本项目
- Natural Earth 数据为公有领域；d3.js 为 ISC 许可

---

## English

**Thailand History Time Machine** is an interactive map of Thai history. Drag the timeline from 2000 BCE to today and watch the kingdoms of Thailand and mainland Southeast Asia (Funan, Dvaravati, Chenla and Angkor, Sukhothai, Lan Na, Ayutthaya, Thonburi, Rattanakosin, plus Burma, Laos, Cambodia, Vietnam and the Malay states) rise and fall, with capitals, key events and World Heritage sites on the map.

Features: an AI Q&A panel (answers with Claude when opened on claude.ai; elsewhere it falls back to keyword search over the site's own data, no API key needed), 18 eras with sub-phases, ghost borders of the previous era, reigning monarchs with Buddhist Era dates, 16 city history cards with sources, a culture & language layer (five cultural regions: Lan Na, Isan, Central Siamese, Southern, Malay-Muslim deep south; 24 cultural milestones with sources), a life & culture section (festivals, Buddha image and architecture styles, everyday life, literature and performance, trade, how neighbouring countries tell the same story, history travel routes, a Thai history glossary), a "report a mistake" link on every card that opens a GitHub issue, pre-Bangkok king cards, war routes, a moving-capitals animation, a China/world "meanwhile" box, a learning path with period quizzes, Thai place-name labels, a Chakri kings mode (Rama I–X reign cards with key events on the map and timeline), 32 historical figures beyond the kings with life events on the map and timeline, person journeys (Naresuan, Taksin, Mongkut, Zheng He), three guided story tours, seven China–Siam routes, place search in Chinese, Thai and English, a place quiz, a Chinese / Thai / English interface, shareable URLs and a mobile layout.

**Run it locally:** `python3 -m http.server 8000` in the repository folder, then open http://localhost:8000 (opening the file directly can't load `geo.json`). An internet connection is needed for d3.js and fonts.

**A note on borders:** pre-modern borders are schematic. Before the late 19th century, Southeast Asian polities were overlapping, tributary spheres of influence (*mandala*) rather than bounded states (Thongchai, *Siam Mapped*). This map approximates each sphere by joining modern provinces, so lines follow today's administrative boundaries. See [docs/REFERENCES.md](docs/REFERENCES.md) (in Chinese) for sources and scholarly debates.

**License:** code under MIT; historical text and compiled data under CC BY 4.0. Geography from Natural Earth (public domain).

Corrections and contributions are welcome via issues or pull requests.
