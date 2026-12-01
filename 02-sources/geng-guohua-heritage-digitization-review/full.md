·文化遗产数字化保护·

# 文化遗产数字化保护与应用研究综述

耿国华1<sup>，</sup>2 ，高 健1<sup>，</sup>2 ，汤 汶3 ， 张 敏1<sup>，</sup>2 ，曾 升1<sup>，</sup>2 ，高宏娟1<sup>，</sup>2 ， 王小凤1<sup>，</sup>2 ，许 阳1<sup>，</sup>2，张雨禾1<sup>，</sup>2，周明全1<sup>，</sup>2

西北大学 文化遗产数字化国家地方联合工程研究中心 陕西 西安2． 西北大学 信息科学与技术学院，陕西 西安 710127；3． 伯恩茅斯大学 创新技术系，英国 普尔 BH12 5BB）

摘要 中国拥有丰富多样的物质与非物质文化遗产，利用数字化技术进行文化遗产的建模、保护与展示，已成为文化遗产保护领域以及计算机图形学、计算机视觉等相关领域的研究热点。 西北大学文化遗产数字化国家地方联合工程研究中心主要在三代文物采集建模设备、智慧博物馆建设、陶瓷器文物虚拟复原、古代人物面貌复原以及秦腔的智能媒体融合全息展演 个方面展开研究。 然而，由于物质文化遗产与非物质文化遗产的本质不同，在建模方法、修复保护技术以及展示形式方面遇到诸多挑战： 现有文物数字化建模设备效率不高，且需要大量人工干预； 文物种类繁多、特征复杂、形态各异、语义丰富，需要开发适合中国文物的知识抽取和知识图谱构建方法，以实现高效的文物组织与展示；对破损文物碎片的形状表示、描述方法以及自动重组的研究；④古代人物面貌的虚拟复原及性别和种族的识别；⑤全息展演技术面临高计算性能需求、艺术与技术融合的精准度、硬件兼容性、实时性、沉浸感和互动性等挑战。 针对这 个方面的需求和挑战，首先，对近些年的相关领域的研究进行综述；然后，总结西北大学文化遗产数字化国家地方联合工程研究中心的系列成果；最后，对文化遗产数字化领域的未来研究方向进行展望。

关键词 文化遗产数字化；智慧博物馆；文物虚拟复原；知识图谱；全息展演技术

中图分类号：TP391． 4

DOI：10． 16152／j． cnki． xdxbzr． 2025⁃01⁃001

Review of research on digital protection and application of cultural heritageGENG Guohua<sup>1，2</sup>， GAO Jian<sup>1，2</sup>， TANG Wen<sup>3</sup>， ZHANG Min<sup>1，2</sup>， ZENG Sheng<sup>1，2</sup>GAO Hongjuan<sup>1，2</sup>， WANG Xiaofeng<sup>1，2</sup>， XU Yang <sup>1，2</sup>， ZHANG Yuhe<sup>1，2</sup>， ZHOU Mingquan<sup>1，2</sup>

（1． National and Local Joint Engineering Research Center for Cultural Heritage Digitization， Northwest University， Xi’an 710127， China； 2． School of Information Science and Technology， Northwest University， Xi’an 710127， China； 3． Department of Creative Technology， Bournemouth University， Poole BH12 5BB， UK）

Abstract China boasts a rich and diverse array of both tangible and intangible cultural heritage． Today， the use of digital technologies for the modeling， preservation， and presentation of cultural heritage has become a research hotspot in the fields of cultural heritage conservation， as well as in related areas such as computer graphics and computer vision． The Cultural Heritage Digitization National⁃Local Joint Engineering Research

Center at Northwest University conducts research in five key areas： 3D modeling equipment for cultural relics from the three dynasties， smart museum construction， virtual restoration of ceramic artifacts， the restoration of ancient human faces， and the intelligent media fusion for holographic performances of Qin Opera． However， due to the fundamental differences between tangible and intangible cultural heritage， many challenges arise in areas such as modeling methods， restoration and preservation technologies， and presentation forms． These specific challenges include： ① Existing digital modeling equipment for cultural relics is inefficient and requires significant human intervention． ② The wide variety of cultural relics， with their complex features， diverse shapes， and rich semantics， necessitates the development of knowledge extraction and knowledge graph con struction methods tailored to Chinese cultural relics for efficient organization and presentation． ③ Research on the shape representation， description methods， and automatic recombination of damaged relic fragments． ④ Virtual restoration of ancient human faces， including gender and racial recognition． ⑤ Holographic performance technology faces challenges such as high computational power demands， the accuracy of the fusion of art and technology， hardware compatibility， real⁃time processing， immersion， and interactivity， while also needing to address cultural differences and audience acceptance issues． In response to these needs and technical challenges， this paper first reviews the relevant literature from recent years， then summarizes a series of achievements by the Cultural Heritage Digitization National⁃Local Joint Engineering Research Center at North west University， and finally discusses future research directions in the field of cultural heritage digitization．

Keywords cultural heritage digitization； smart museums； artifact virtual restoration； knowledge graphs； holographic performance technology

中国拥有丰富的物质与非物质文化遗产，这些文化遗产是中国各个历史时期和中华文明的重要象征与传承载体 如今 数字化技术在文化遗产的建模、保护与展示中的应用已成为文化遗产保护及计算机图形学 计算机视觉等领域的研究焦点。 然而，由于物质文化遗产与非物质文化遗产在本质上的差异 导致它们在建模方法 修复保护技术以及展示方式上存在显著不同 目前 亟需解决的关键问题主要包括 文物的数字化建模与表示 虽然现有设备能够获取大多数文物的表面信息 但扫描过程中存在采集效率低 人工干预需求高等问题。 因此，需研发能够实现文物位置无移动下的全自动扫描的设备 由于文物种类繁多 特征多样 形状各异且语义丰富 在构建智慧博物馆的过程中 难免面临文物异构表示与高效组织的挑战 因此 需要开发适用于中国文物的知识抽取与知识图谱构建方法 实现高效的文物组织与展示 破损文物的虚拟修复与复原是数字文化遗产保护的核心任务之一 但破损文物碎片的自动重组一直是计算机图形学的难题之一 因此 需要设计有效的形状表示与描述方法以支持文物碎片的自动匹配与拼接 古人面貌的虚拟复原及性别 种族的判别对于研究人类进化与变迁至关重要 但由于颅骨表面组织厚度缺失，许多重要信息难以直接提供证据。 因此，需要设计针对颅骨的处理方法，以挖掘更多有效信息，为人类学 考古学与法医学提供数据支持 戏曲作为非物质文化遗产的重要组成部分，其中发源于陕西和甘肃一带的秦腔以其独特的艺术魅力和地方特色成为研究重点 因此 结合计算机视觉与虚拟现实技术 开发智能媒体融合的全息展演技术 也成为数字文化遗产保护领域的热点问题。

针对上述需求与技术挑战 西北大学文化遗产数字化国家地方联合工程研究中心经过多年的研究 取得了一系列成果 包括三代文物采集与建模设备 智慧博物馆建设 陶瓷文物的虚拟复原古人面貌复原以及秦腔的智能媒体融合全息展演技术等 本文从以上 个方面对近些年的相关文献进行综述 然后总结西北大学文化遗产数字化国家地方联合工程研究中心的系列成果 最后 对文化遗产数字化保护领域的研究进行展望。

## 1 基于三维扫描的文物数字化建模方法

## 1．1 三维扫描方法研究现状

三维扫描是利用光学成像对文物几何形状建模的一种重要手段 由于不同文物材质对光的反射 折射 散射作用不同 文物表现出不透明 半透明 透明 高光等情况 文物材质属性类别与三维扫描数据质量密切相关 等人研究了如何对半透明物体的三维扫描数据进行误差补偿 并<sub>通过实验验证了所提方法的有效性</sub>［1］等人提出了抑制间接光照的极线成像原理 从而实现互反射表面和半透明物体的三维扫描<sup>［2］</sup>；等人使用虚线投影和互补格雷码分别用于提高半透明物体表面的对比度和解码准确性，实现半透明物体的精确三维测量<sup>［3］</sup>；Chiba 等人提出一种基于多尺度分析的光传输矩阵估计方<sub>法 测量复杂反射物体的形状</sub>［4］ <sub>等人利用</sub>极线成像和区域条纹投影对互反射表面进行三维<sub>扫描</sub>［5］ <sub>等人通过投射多频条纹对半透明物体</sub><sub>三维扫描的几何误差进行补偿</sub>［6］ <sub>等人提出一</sub>种基于微频率偏移的投影技术 消除三维扫描中<sub>互反射影响</sub>［7］ <sub>等人利用傅里叶单像素成像</sub>对半透明和存在互反射的物体进行高精度重建但需要投射的图案数量很多，耗时很长<sup>［8⁃9］</sup>；Jiang<sub>等人提出并行单像素成像</sub>［10］ <sub>等人进一步提出</sub>了投影并行单像素成像 可以在互反射 次表面散射等全局光照干扰下直接进行三维扫描 但对半<sub>透明物体的测量准确性依然较低</sub>［11］ <sub>等人</sub>提出一种基于频移的互反射下三维扫描方法 但需要使用高频调制光源 从而限制了它的应用范<sub>围和灵活性</sub>［12］ <sub>等人提出一种基于周期线条</sub>纹和互补格雷码的半透明物体高精度三维扫描方<sub>法</sub>［13］ <sub>以上研究为解决不同文物材质在三维扫</sub>描中的挑战提供了多种有效的技术方案 包括误差补偿 光照抑制 投影技术优化等 然而针对半透明物体和复杂反射表面的高精度三维扫描仍面临一些技术挑战 如计算效率 准确性提升和应用范围的扩展等 因此 如何进一步提升扫描效率和精度 仍然是未来研究的重要方向

## 1�2 面向文化遗产数字化采集的第三代扫描设备

在国家重点研发计划 多样性文物智能采集关键技术研发 课题的支持下 项目团队成功研制了自动化文物扫描仪 见图 该扫描仪主要由结构光三维扫描仪 高分辨率彩色相机 多自由度机械臂以及大直径旋转平台组成 针对传统扫描设备在文物外观采集过程中效率低、需大量人工操作等瓶颈问题 项目团队突破了多项关键技术 实现了文物外观几何形态与彩色纹理的全自动数字化采集 文物放置在旋转平台中央的固定区域，整个采集过程中保持静止，降低了对文物可能造成的损伤风险 机械臂配备结构光三维扫描仪和高分辨率彩色相机 可同步采集文物表面的几何形状与彩色纹理 大尺寸文物的外观采集可在数分钟内完成，精度达 0�05 mm。 这一成果已被新华社 陕西都市快报 西安晚报等多家媒体广泛报道 并在中国国家博物馆的文物数字化工作中得到了实际应用。

![](images/2be245090024960cdb72d00850d35eb987590598135bb32909455029a2296036.jpg)  
图1 自动化文物扫描仪  
Fig． 1 Automated heritage scanner

## 2 面向智慧博物馆的文物知识图谱构建

博物馆是文化遗产保护和传承的重要场所之一 通过收藏 保护和展示物质与非物质遗产 展现人类发展过程中在文化教育 社会进步 科学技术等领域的成就 随着物联网和人工智能技术的迅猛发展，智慧博物馆的建设和推广已成为一种趋势 以克服数字博物馆和虚拟博物馆展陈手段单<sub>一 交互形式受限 文物信息挖掘不足等问题</sub>［14⁃16］然而 由于我国文物资源种类繁多 数量庞大 导致文物数据呈现多源异构性 缺乏统一高效的组织形式和明确的相关性 通过知识图谱技术 可以利用文物之间的关系形成三元组 构建文物知识<sub>库</sub>［17⁃19］ <sub>实现文物信息的高效组织与管理</sub>［20］

## 2�1 文化遗产领域知识图谱研究现状

随着互联网资源的迅猛增长 知识图谱自年由 提出以来 在搜索问答及人工智能等领域得到了广泛应用 知识图谱可分为通用知 识 图 谱 （ 如 OpenCyc<sup>［21］</sup> 、 WordNet<sup>［22］</sup> 、 DBpe⁃［23］ ［24］ ［25］<sub>和</sub> ［26］ <sub>等 和领域知识图</sub>谱（ 如 Palantir5、 PlantData6、 Ace KG7 和 Euler8等），已在金融、学术研究、公安等多个行业实现应用，为后续研究提供了重要的理论和技术支持。

多位研究者对知识图谱进行了定义。 Xu 等人认为，知识图谱是将信息整合到本体中，并通过推理机推导新知识的组织结构<sup>［27］</sup>；Wang 等人则定义其为由实体和关系组成的多关系图，其中实体为节点，关系为边<sup>［28］</sup>；Ji 等人则将知识图谱视为由实体 关系和事实组成的集合 事实通过三元组表示，即头实体、关系和尾实体<sup>［29］</sup>；Hoffart 通过为实体和事实添加时间戳，提升了时空信息的表达能力<sup>［30］</sup>；Dong 等人将知识表示为概率形式，通过校准后的事实正确性概率构建更精确的大规模<sub>知识图谱</sub>［31］ <sub>等人提出了一种从语料库自动</sub>构建的概率分类法 重点整合精确和模糊知识 尤<sub>其是 关系</sub>［32］ <sub>改进了自动分类法的</sub>质量 解决了数据稀疏问题 但分类质量仍需关<sub>注</sub>［33］ <sub>知识计算引擎集成了多种算法与</sub>解决方案，提供标准接口支持知识学习与计算领域知识图谱，尤其在地理信息、医学和电子商务等<sub>领域 注重专业知识的深度</sub>［34］ <sub>等人提</sub>出了工程设计语义集成方法，促进了机械零件设计和制造中的知识自动化<sup>［35］</sup>。

随着博物馆向智慧化发展 文物领域的知识组织和共享面临新挑战，国内外学者积极研究文物知识图谱以支持文物保护与传承 国外如大英博物馆 荷兰国立博物馆和俄罗斯文化遗迹云平台等已在文物领域构建知识图谱，推动了资源共享与多语言访问，提升了博物馆的访问量<sup>［36⁃38］</sup>。国内如山西博物院 天津大学等也在文物领域进行知识图谱研究 致力于文物知识的挖掘 组织和服务，推动了博物馆智慧化发展<sup>［39⁃40］</sup>。

## 2�2 面向智慧博物馆构建的文物数字化表示方法

当前 构建文物知识图谱面临诸多挑战 主要包括：① 有监督的文物实体抽取方法<sup>［41⁃44］</sup>依赖大量标注数据 而中文构词具有特殊性 增加了抽取的难度 文物关键词相对稀少 但文物间关系复杂多样 关系表征成为关键问题 文物数据的多源异构性使实体对齐方法的精确度降低，增加了构建知识图谱的难度 为应对上述挑战 项目组针对文物领域的知识图谱构建技术开展了深入研究 围绕文物实体抽取 关系抽取 实体对齐以及知识图谱补全等关键问题 提出了一系列创新方法<sup>［45］</sup> 。

## 文物实体、关系抽取方法

提出一种基于自训练的半监督文物实体抽取方法<sup>［46］</sup>。 首先，为解决中文文物实体构词的<sub>特殊性 采用 语言模型</sub>［47］ <sub>生成词表示 动</sub><sub>态提取实体的上下文特征 接着 利用</sub> ［48］和 CRF 模型<sup>［49］</sup> 进行特征提取和实体标注，预测全局最优的标签序列 最后 提出了一种基于双重标注样本选择策略的自训练算法 通过双重标注选取高置信度样本 从而实现文物实体的抽取

2） 提出一种基于词注意力机制的胶囊网络文物关系抽取方法<sup>［50］</sup>。 首先，融合字和词的嵌入特征以及词性位置信息 同时将语义和语序信息作为网络的输入 然后 针对文物文本关键词的稀疏性问题 提出了一种基于词注意力机制的动态路由算法 通过赋予信息词较高权重 迭代修正连接强度 解决关键词稀疏问题 句子中词语相对实体的位置信息如图 所示 最后 针对实体间的多重关系建模 利用转换矩阵对胶囊实例化参数进行预测。

<table><tr><td>句子</td><td>再次</td><td>参观</td><td>[陕西历史博物馆]</td><td>,</td><td>那件</td><td>[谷纹玉璧]</td><td>...</td></tr><tr><td>位置 d1</td><td>-2</td><td>-1</td><td>0</td><td>1</td><td>2</td><td>3</td><td>...</td></tr><tr><td>位置 d2</td><td>-5</td><td>-4</td><td>-3</td><td>-2</td><td>-1</td><td>0</td><td>...</td></tr></table>

(a)单个实体对的实体位置信息

<table><tr><td>句子</td><td>[汉朝]</td><td>著名</td><td>玉器</td><td>[谷纹玉璧]</td><td>出土于</td><td>[陕西省周至县]</td></tr><tr><td>位置 d1</td><td>0</td><td>1</td><td>2</td><td>3</td><td>4</td><td>5</td></tr><tr><td>位置 d2</td><td>-3</td><td>-2</td><td>-1</td><td>0</td><td>1</td><td>2</td></tr><tr><td>位置 d3</td><td>-3</td><td>-2</td><td>-1</td><td>0</td><td>1</td><td>2</td></tr><tr><td>位置 d4</td><td>-5</td><td>-4</td><td>-3</td><td>-2</td><td>-1</td><td>0</td></tr></table>

(b)多个实体对的实体位置信息  
图2 句子中的词语相对实体的位置信息  
Fig． 2 Information about the position of words in a sentence relative to the entity

## 2� 2．2 文物知识图谱构建方法

1） 提出一种基于多特征相似度的文物实体对齐方法<sup>［45］</sup>，流程如图 3 所示。 首先，提取百科网站文物数据的实体属性 实体摘要和实体全文特征 通过相似性度量 从字符 词语和句子 个不同尺度获取实体特征 然后 融合实体属性 实体摘要和实体全文特征，构建文物实体对齐模型。通过从 个尺度分别获取实体特征 可以有效提高实体对齐的精确率

提出一种融合实体类型的 文物知识图谱补全方法<sup>［45］</sup>，网络结构如图4 所示。 为实现文本语义的增强表示 首先 在实体语义信息中融合实体类型 消除违反类型约束的反例影响 从而增强文本语义 接着 针对稀疏性问题 使用多头注意力机制获取文本特征有效识别隐含关系；最后 采用两阶段学习模式 先利用大量无标注数据预训练 BERT 模型<sup>［51］</sup>，再利用少量标注文物三元组对模型进行微调，从而有效解决标注文物数据缺乏的问题。

![](images/962d100f481054fff0ef7c00153a2bb3a38bc78f9eeb2ba5e4a9dd04ebbe08eb.jpg)  
图3 基于多特征相似度的文物实体对齐流程

Fig． 3 Multi⁃feature similarity⁃based alignment process for artifact entities  
![](images/249996c3b43e17f42252ec7ddae422ec6d568ee2f2a6bd6acc685424f0528597.jpg)  
图 融合实体类型信息的 文物知识图谱补全模型  
Fig． 4 A complementary model for BERT artifact knowledge graph fusing entity type information

提出一种多层级视点描述子驱动语义抽<sub>取规则到语义的转化</sub>［45］ <sub>设计一种多层级视点</sub>描述子 具体过程如下 基于均匀球状观察视点模型 根据模型投影边缘的倒角距离进行分区域比较 获取最优观察视点 并将该视点作为下一层的种子点 逐层细分以获取不同层级的轮廓视图为三维模型提供一组基于轮廓信息的二维视图接着 通过计算这些视图的圆度 矩形度 视觉主轴和对称性等特征 构建描述子 并建立语义抽取规则 实现从特征到语义的转化

提出基于词袋机制的阈值视觉词直方图<sub>抽象描述方法</sub>［52］ <sub>阈值直方图抽取过程如图 所</sub>示 为了提取三维模型的少量观察视图及抽象描述语料 首先 利用三维模型的正交投影深度图分析深度变化熵和分布熵 种信息熵 根据信息量筛选出最优的视图 接着 采用分散视点选择算法自动选择全局代表性视图 最后 提出基于词袋机制的阈值视觉词直方图抽象描述方法 用以解决三维模型的抽象描述问题

## 文物实体数字化重建方法

提出一种二维几何图像表示三维网格的<sub>方法</sub>［53］ <sub>从图像上分割出原三维模型的显著区域</sub>

以支持高级语义标注 首先 利用欧拉回路计算平滑切割路径 将三维网格切割为单连通曲面 并将其参数化到平面单位矩形上 接着 采用容量约束 Delaunay 三角剖分法<sup>［54］</sup> 计算接近蓝噪声谱特征的点分布信息，利用网格松弛算法保持顶点的拓扑关系 同时将面片移动到整数坐标点位置进行翻折 最后 通过局部仿射变换对应三角面来填充图像中的空白部分 这种方法有效实现了三维曲面网格和二维图像中顶点之间的一一映射，生成了顶点曲率 法向 形状指数等属性的对应图像，从而实现了对三维模型显著区域的抽取和高级语义标注。

![](images/0a4c8481330d79002d3534f1c2daaf6bf5ef517ecb52161d5eef03767deb3192.jpg)  
图 阈值词直方图抽取过程  
Fig． 5 Threshold word histogram extraction process

2） 提出一种可扩展、推理和共享的层次结构，用于表示三维模型视觉知识本体<sup>［55］</sup>，利用该方法对不同地形草图进行重建 结果如图 所示针对三维模型视觉知识本体的表示 首先 将宏观领域分类的顶层作为三维模型视觉知识本体的基本类别 并基于这些类别建立实体和关系字典 通过构建带权有向图来表示相关知识 接下来 将上层分类的实体 具体实例及其属性值设为顶点 将关系词汇及属性名设为边 自上而下建立三维模型视觉知识的基础本体 同时自下而上添加具体的三维模型实例、关系及属性值；最后，融合 Con⁃ceptNet 等常识库的相关知识，以进一步丰富知识库 实现三维模型的语义检索与第一人称草图地形的三维重建。

![](images/0441028adbd8bb59f20b218899b7a477c39d66d0c4ee185affeaa53956fd2f47.jpg)  
图6 不同地形草图重建三维空间实例对比与展示  
Fig． 6 Comparison and demonstration of examples of reconstructing 3D space from different topographic sketches

## 3 破损文物虚拟修复

计算机辅助的文物碎块自动拼接技术能够减少人工修复过程中对文物可能造成的二次损害，<sub>并加速文物的复原过程</sub>［56］ <sub>然而 文物的虚拟复</sub>原仍然面临一些挑战 针对数量庞大的未经精细分类的文物碎块，现有的自动拼接方法<sup>［57⁃59］</sup> 面临碎块邻接关系复杂 直接拼接时间复杂度高等问题 文物碎块的断裂面可能因受损而缺失几何特征 从而导致碎块无法正确拼接或出现拼接错误<sup>［60］</sup> 。

## 3� 1 文物碎片分类与拼接现状

Huang 等人提出了一种激光雷达点云分类工作流程 该流程将多尺度特征提取与基于流形学<sub>习的降维相结合</sub>［61］ <sub>等人基于注意力机制提</sub>出 算法 在三维点云分类任务中展现了较好的鲁棒性和有效性，适用于兵马俑碎片的分类<sup>［62］</sup>；Wang 等人根据不同物体形状的不规则性，提出一种端到端姿态鲁棒图卷积网络<sup>［63］</sup>；Yang等人针对小样本问题提出了一种跨模态特征融合网络，该网络通过训练基于投影与基于点的 2 种模型以学习和融合深度图像和点云数据特征，用于 3D 点云分类<sup>［64］</sup> 。

西北大学可视化技术研究所团队提出一种结构与纹理融合的三维文物孔洞修复方法<sup>［65］</sup>；魏明强等人针对中国出土青铜器碎片提出了多元数字化补配框架 对不同缺块类型提出不同的补配方法，提高了文物补配的效率<sup>［66］</sup>；王乐乐针对黄骅市博物馆馆藏残损石造像文物提出了轴对称虚拟修复方法 用石像对称部位中完好的区域来镜像修复破损区域，局限性较大<sup>［67］</sup>。 除了对青铜器、瓷器等文物进行碎片拼接外 也有学者对壁画图像 破损雕像等无法拼接的文物的缺损部位进行数字虚拟修复研究 张豪远等人通过在多尺度空间中提取破损壁画的纹理特征，充分挖掘图像已知的<sub>可用信息对壁画缺失内容进行填补</sub>［68］ <sub>等人</sub>提出一种基于回归模型的文物几何修复方法对重<sub>庆大足千手观音像的手指部位进行修复</sub>［69］

针对上述问题 项目组面向兵马俑虚拟复原问题 围绕文物碎片的精细分类和拼接展开了以下研究。

## 3�2 面向兵马俑虚拟复原的文物碎块精细分类方法

提出了一种基于深度学习的三维文物碎块精细分类方法<sup>［70］</sup>。 由于三维文物碎块数量有限且标注工作耗时耗力 首先 采用对抗生成策略在训练过程中动态生成增强样本 以解决现有有监督学习对大量训练样本的依赖 随后 在分类网络的损失函数中引入焦点损失 使得网络在训练过程中对少量样本和难分类样本给予更多关注 从而降低样本不均衡带来的负面影响 提高碎块分类的准确率。

## 3�3 面向陶瓷器类文物的碎片拼接方法

## 基于关键点描述子的三维文物碎块拼接

提出了一种基于关键点描述子的三维文物碎<sub>块拼接方法</sub>［71］ <sub>该方法利用完整的文物作为拼</sub>接模板 首先 在文物模板和碎块的原始面上检测关键点，通过关键点描述子的相似性度量来确定碎块之间的邻接关系，从而减少匹配碎片的搜索空间。 确定碎块匹配关系后，在断裂面的特征点集上定义描述符曲线 将特征点及其描述符曲线作为匹配特征 实现碎块的精确对齐 这种方法在断裂面几何特征较少的情况下，能够有效地完成文物碎块的拼接 应用于秦俑碎片的自动拼合中 成对碎片拼接和多碎片拼接的效果如图 和8 所示。

![](images/20a7326f771d7417ce3ac50bda43d2f734011257a590d654bb8e103e09f0d925.jpg)  
(a)第1组

![](images/f50b2bad6923cc1b3e5769ecae862000d8304261cbbfb008f922c4b188cfa278.jpg)  
(b) 第2组

![](images/d7122919e158642785b71da23a2cb149ea6f92e9615fcf196b5182f7daf2d303.jpg)  
(c) 第3组

![](images/978adb3fbdfdcfe2b4c4b362528e241adae02d2663ff0ca893e405d3d3a22374.jpg)

![](images/914f2c5d8d5197c9f9d68dc1c9b7d8086340c1024238f1a9c1c597d52ff8abb2.jpg)  
(d) 第4组

![](images/01006055c939ea0d1745e383ff09aa9beae2cbac6c58bdff46375c773098463d.jpg)  
(e) 第5组

![](images/f14c159ec3299f6cd8439a463b5cc71bb5857a2675cb3e124d5f92149e4aa115.jpg)

![](images/de04b29b17c8dc9eb11e9813b8162390401391f0c1e8c3d919150f5af5b2d68d.jpg)  
(f) 第6组  
图 秦俑成对碎片拼接结果

Fig． 7 Pairs of Terracotta Warrior pieces splice results  
![](images/0a1c713e4dd3f3e80d5575a0167bbf9060775fef568f867f50e83d6016d1e83e.jpg)

![](images/25acc3cac067e32f62b75a3da02681ce5b6d1573f051e38196229ce72f0343dc.jpg)  
(a)整俑参照

![](images/a02277d3360f92466ab08a1189b14f6a917a56d27156daa2d585c4cef9dcb7f3.jpg)  
(b)待拼接碎片  
(c)碎片拼接结果  
图 秦俑多碎片拼接结果  
Fig． 8 Terracotta Warrior multi⁃fragment splice results

## 3．3．2 基于鲸鱼算法的文物碎块图像拼接方法

针对文物碎片图像的拼接问题 提出了多阶段协同优化的直觉模糊熵鲸鱼算法 以提高文物<sub>碎片图像的拼接准确率</sub>［72］ <sub>首先 利用 序</sub><sub>列</sub>［73］<sub>和动态随机对立学习策略实现种群质量的</sub>双重优化 其次 构造复合非线性自适应惯性权重，并设计周期性正弦直觉模糊熵进行全局优化，引入贝塔函数作为扰动因子以探索可能的全局最优解区域 同时 设计了非线性调节因子以在潜在全局最优解区域进行局部精细搜索 柯西变异策略则增强了优秀个体在无序竞争后存活和繁衍的能力 通过这些策略的结合 该算法在多阶段迭代中能够加速捕获全局最优值 并提高收敛精度应用该算法对陶瓷碎片图像进行拼接的效果如图9 所示。

![](images/2fbd0fbf69d312a739568572ac0d8f0c3ab85e294cef6944458c6f779274f3ce.jpg)  
图9 陶瓷碎片拼接结果  
Fig． 9 Ceramic shards splicing results

## 3� 4 文物虚拟修复方法

## 3．4．1 点云形状补全框架

提出基于多尺度和折叠结构的点云形状补全<sub>框架</sub>［74］ <sub>技术路线如图 所示 项目组针对兵</sub>马俑碎块的不同缺损问题 采用卷积与池化对残缺点云进行编码，结合多尺度结构和折叠结构进<sub>行解码 以实现对残缺兵马俑的补全操作</sub>［75］

## 碎片显微图像分类网络

提出融合注意力机制的无监督文物碎片显微<sub>图像分类网络</sub>［76］ <sub>网络结构如图 所示 针对</sub>陶瓷显微图像中样式相同但文物不同的问题 采用了一种基于类别样式的深度网络作为主干网络进行分类 为了提升网络在陶瓷显微图像中提取微观特征的能力 引入了注意力机制模块 该网络能够有效地将图像的样式信息与类别信息分离，从而避免样式信息对分类结果的影响。

![](images/dd7bb9b6656f7fae6bc21090e103dea085e7e53fb3129d5c5a8dc4e47db9604d.jpg)  
图 形状补全技术路线图  
Fig． 10 Shape completion technology roadmap

## 3．4．3 小样本分割聚类方法

提出了一种基于自注意力机制与融合卷积神经网络的小样本分割聚类方法（EGG⁃Net）<sup>［77］</sup>，网络结构如图 所示 设计了一种结合动态图卷积和边卷积的编码器 动态图卷积采用基于自注意力机制的 k 近邻方法学习点云的局部和全局特征，边卷积用于学习点云的局部拓扑结构。 针对自注意力机制 引入了基于结构感知的损失函数以提高训练效率和准确率 在预训练模型的基础上 项目组通过对兵马俑数据的调优 实现了对小样本的分割与聚类

## 4 古人面貌虚拟复原

颅骨面貌复原和颅骨身份识别在颅面形态信息学中占据重要地位 广泛应用于法医学 人类学、考古学和医学整形等领域。 通过颅面数字化模型 结合计算机辅助技术进行颅骨面貌复原和身份识别 代表了信息科学与颅面形态学的跨学科应用 并成为计算机图形学与人类学的研究热<sub>点</sub>［78⁃80］ <sub>然而 目前研究仍面临以下挑战 颅</sub>面稠密点的对应关系精度不足 颅骨生物特征识别过程主观性强且测量复杂 颅骨与面貌之间复杂的非线性映射关系表达不充分 导致内在

特征表示能力有限。

![](images/026773cfa360d548df95c08b8ef2886bbe28ced66218fe71eac734901de6693b.jpg)  
图11 融合注意力机制的无监督文物碎片显微图像分类网络结构图

Fig． 11 Structure of unsupervised artifact fragmentation microscopic image classification network incorporating attention mechanism  
![](images/991fa8f46c97847d96c3d546e02a3574c0b692b77cea1f3065460e94ca66097d.jpg)  
图 12 EGG⁃Net 网络结构图  
Fig． 12 EGG⁃Net network structure

## 4� 1 颅骨面貌复原研究现状

传统颅骨面貌复原依赖解剖学专家或艺术家根据经验手工操作 过程主观且耗时 且不同复原者可能得出不同结果 随着 数字化和计算机图形技术的发展 计算机辅助复原方法逐渐兴起<sup>［81⁃82］</sup>。 这些方法通常通过选择通用或特定的颅面模板并进行变形来重建面貌<sup>［83⁃84］</sup>，或通过将参考颅骨的变形应用于目标人脸<sup>［85⁃88］</sup>。 然而，这些方法未能充分考虑个体间软组织厚度的差异同种族人群面貌特征一致 导致模型偏差 并可能在模板与目标颅骨差异较大时产生不自然的复原结果。

统计形状模型方法<sup>［89⁃90］</sup> 是模板变形的改进，通过构建三维颅面数据库挖掘人脸与颅骨之间的潜在关系，减少模型偏差，从而提高复原精度。等人使用 构建组合统计形状模型 实<sub>现面部重构</sub>［89］ <sub>王琳等人通过径向曲线表示颅面</sub>特征，结合先验知识进行面皮数据的求解<sup>［91］</sup>。 近年来 机器学习被广泛应用于该领域 研究者采用<sub>监督式回归方法提取颅骨与人脸的关系</sub>［92⁃96］<sub>等人通过潜在根回归预测面部形状</sub>［92］Paysan 等人使用岭回归重建面部外观<sup>［93］</sup> ；Huang<sub>等人通过偏最小二乘回归映射颅骨与面皮</sub>［94］等人使用支持向量回归建立颅骨到人脸的映射<sup>［95］</sup>；Deng 等人在特征子空间中实现了映射建模<sup>［96］</sup>。 此外，Madsen 等人提出一对多的面貌复<sub>原方法</sub>［97］ <sub>陈仲晗等人则采用测地回归法结合偏</sub>最小二乘回归建立颅骨与面部形态关系<sup>［98］</sup>。

## 4�2 颅面形态学体系的古人面貌分析方法

为了应对上述挑战 项目组将体质人类学知识作为先验信息，结合统计分析、图像处理技术和深度学习方法，完善颅面形态信息学的研究内容，满足相关领域的实际应用需求<sup>［99］</sup>。

## 4�2�1 颅骨稠密点对应方法

提出了一种基于分层优化策略的颅骨稠密点对应方法和基于区域曲率图的面皮稠密点对应方<sub>法</sub>［100］ <sub>其算法流程如图 所示</sub>

![](images/f98d722bd251b6b80de4e0cad25ad1bc4af01a26509d077f6e0575f73a26d84a.jpg)  
图 颅骨稠密点对应和面皮稠密点对应方法流程图  
Fig． 13 Flowchart of cranial density point correspondence and facial skin density point correspondence methods

颅骨稠密点对应分为粗略对齐和精确对齐<sub>个步骤 在粗略对齐阶段 使用 算法</sub>［101］剔除误匹配点对 在精确对齐阶段 应用<sub>树</sub>［102］<sub>提升搜索效率 并通过几何特征约束进一</sub>步剔除误匹配点 在面皮稠密点对应过程中 采用特征点的区域曲率图描述符匹配相似的局部形状点 利用曲率图子区域的点对应搜索策略以减少丢失区域的影响并提高搜索效率 然后 在保证几何一致性的前提下 利用奇异值分解方法计算面皮点云的刚体变换实现粗略对齐 最后 通过引入动态迭代系数改进迭代最近点算法 实现面皮的精确对齐

## 4�2�2 颅骨性别识别方法

提出了一种基于小波变换和傅里叶变换的颅骨性别识别方法 以及一种基于改进卷积神经网<sub>络和支持向量机的颅骨种族识别方法</sub>［103］ <sub>其算</sub>法流程如图 所示

在性别识别中 首先 通过小波变换和傅里叶变换对颅骨的眶上缘和额骨矢状弧形态进行特征提取 然后 将这些特征融合 并采用支持向量机构建分类器 实现性别识别 在种族识别中 首先，对卷积神经网络 LeNet5 模型<sup>［104］</sup>进行改进，以提取颅骨多视图图像特征 接着 设计并行支持向量机模型构建分类器 实现种族识别

![](images/be6c3a39d5b9986949c99070a4b4fb2b1fcbcf26649da80cfe7eaf9067a6dc9e.jpg)  
图 颅骨性别识别和颅骨种族识别算法流程图  
Fig． 14 Flowchart of cranial gender recognition and cranial race recognition algorithms

## 4� 2�3 颅骨面貌复原方法

1） 提出了一种基于区域融合策略的颅骨面貌复原方法和一种基于改进生成对抗网络的颅骨面貌复原方法<sup>［105］</sup>。 在区域融合的复原方法中，首先 将颅骨和面皮划分为 个局部特征区域接着，应用高斯过程潜变量模型将这些区域映射到低维潜空间中 从而构建区域间的映射关系通过训练最小二乘支持向量回归模型，可以准确地实现颅骨区域与面皮区域之间的映射 最终通过融合这些局部区域的信息，完成了整体面貌的复原。 在改进的生成对抗网络方法中， 设计了分层结构的生成器和鉴别器 每个生成器和鉴别器结构都包括 个全局网络和 个局部网络 分别对应左眼、右眼、鼻子、嘴巴和框架轮廓）。 此外 生成器还配备了一个融合网络 用于合成最终的人脸图像 自注意力机制被引入到生成对抗网络中，以有效建模空间区域之间的广泛关系，同时综合对抗损失、像素损失、特征匹配损失和局部传输损失作为网络的整体损失函数 这一改进的生成对抗网络模型成功实现了颅骨面貌的复原 具体的复原结果见图 15。 改进生成对抗网络的颅骨面貌识别方法的详细流程图见图16。

![](images/9f7882cb694583060f763167c25bbfdc9ed3b0051cd57aa647763d29024774f6.jpg)  
图 颅骨和面皮各个区域复原分区结果  
Fig． 15 Results of recovery of various regions of skull and facial skin

![](images/9ddc74d63b493e142a0216775f1a13c30ff7e3601d9314b8c632ae8f65f1e7e7.jpg)  
图16 基于改进生成对抗网络的颅骨面貌识别方法流程图  
Fig． 16 Flowchart of cranial face recognition method based on improved generative adversarial network

提出了一种基于最小二乘正则相关性分析的颅骨面貌识别方法 以及一种基于视图特征<sub>和形状特征融合的颅骨面貌识别方法</sub>［106］ <sub>在最</sub>小二乘正则相关性分析识别方法中 首先 构建颅骨和面皮的统计形状模型 并将这些模型投影到形状参数空间中 接着 通过最小二乘正则相关性分析方法提取出主要的相关信息 进而建立全局和局部的相关性分析模型 以评估整体及局部的相关性 最后 利用这些建立的模型 计算未知颅骨与面皮数据库中每张面皮的匹配程度 从而得出最终的识别结果 在视图特征与形状特征融合识别方法中 首先 应用多视图神经网络学习颅骨和面皮的多视图特征 并通过特征值归一化生成尺度不变的波核特征 以便有效提取形状特征 然后 通过核典型相关分析 方法 将视图特征与形状特征进行融合 形成颅骨和面皮的特征向量表示；最终，通过计算这些特征向量之间的相关系数来实现颅骨面貌的识别。

## 5 面向戏曲全息展演的角色生成方法

中国戏曲拥有悠久历史和丰富的剧种 是中华民族传统文化的重要组成部分 且在中华文明中占有重要的精神和非物质财富地位 其中 秦腔起源于陕西和甘肃地区的古代民间歌舞 但由于地域因素的限制以及时间的推移 越来越多的年轻人对这种传统民俗表演的兴趣逐渐减弱<sup>［107］</sup>。 为了传承和保护秦腔这一戏曲文化，可以通过将现代技术与秦腔表演艺术融合，例如应用虚拟现实技术等手段 实现秦腔表演形式的多样化 项目组围绕秦腔的全息展演展开研究 主<sub>要集中在人体动作识别</sub>［108⁃109］ <sub>人脸图像卡通</sub>化<sup>［110⁃111］</sup> 以及三维人体姿态识别<sup>［112⁃113］</sup> 等方法上。

## 5�1 人体动作识别与风格化方法研究现状

2017 年，Li 等人提出了分层式共现网络将骨架数据重塑为 矩阵 通过<sub>进行动作识别</sub>［114］ <sub>但传统网络难以捕捉关节间</sub>的自然信息 人体骨架可通过图形结构表示 图神经网络（GNN）擅长处理此类数据并建模节点关系<sup>［115⁃116］</sup> 。 基于此，2018 年，Yan 等人提出了时空图卷积网络（ST⁃GCN），将图卷积网络（GCN） 应用于骨架数据的动作识别<sup>［117］</sup>。 2019 年，Si 等人提出了图卷积与 LSTM 结合的 AGC⁃LSTM（atten⁃tion enhanced graph convolutional LSTM）， 有效捕捉空间和时间特征<sup>［118］</sup>。 同年，Shi 等人提出双流自适应图卷积网络（2s⁃AGCN），将自注意力机制和预定义邻接矩阵结合，表示关节间的关系<sup>［119］</sup>。2020 年，Zhang 等人提出语义引导神经网络（SGN），增强了节点特征表达能力<sup>［120］</sup>。

人脸图像卡通化是将真实人脸图像转化为卡通风格图像，同时保持身份信息和纹理细节。 随着生成对抗网络（GAN）的发展，2014 年 Goodfel⁃等人提出的 成为图像转换的主流方法<sup>［121］</sup> 。 2017 年，Isola 等人提出 Pix2Pix<sup>［122］</sup> ，使用条件生成对抗网络 进行图像转换 但需要配对数据集。 Zhu 等人提出 CycleGAN<sup>［123］</sup>，通过双向生成对抗网络实现无配对数据集的转换，适用于人脸卡通化 但生成的图像边缘不够清晰2017 年，基于 GAN 和变分自编码器（VAE） 的无监督图像转换网络 UNIT<sup>［124］</sup>和 MUNIT<sup>［125］</sup>进一步<sub>扩展了图像转换能力 年</sub> ［126］ <sub>通过</sub>注意力机制改善图像转换效果，但无法改变图像形状。 Chen 等人提出 CartoonGAN<sup>［110］</sup> ，能在景物图像上取得较好效果 但对人脸图像的卡通化效果 有 限。 2019 年， U⁃GAT⁃IT<sup>［127］</sup> 改 进 了 Cy⁃cleGAN，通过自适应图层归一化等技术改善了纹理和几何形状的转换，取得了更理想的人脸卡通<sub>化效果 年</sub> ［128］<sub>通过重用判别器</sub>进行编码实现简化的无监督图像转换，但在人脸卡通化上的效果仍需提升。

## 5� 2 面向智媒融合全息展演的人体动作识别

1） 提出基于时空图卷积神经网络（spatialtemporal graph convolutional networks，ST⁃GCN） 的<sub>秦腔人物动作识别模型</sub>［129］ <sub>该模型引入了多头</sub>图注意力和通道注意力机制 图注意力机制能够获取中心节点与其不同邻居节点之间的注意力系数 有助于模型学习结构信息 通道注意力机制则使模型能够专注于重要的通道特征 通过结合这种机制 可以显著提升特征提取能力 此外 模型还提出了一种基于多流的拓展时空图注意力网络模型 该模型首先引入时间扩展模块 通过为帧间多个相邻关节对应的顶点添加边来扩展时间维度的采样区域。 然后，利用多流网络框架整合关节点、骨骼及它们各自的运动信息，以提高模型的性能。

2） 提出一种融合通道注意力模块（SENet）的时空图卷积网络（ST⁃GCN）模型进行人体动作识别和基于 优化的新型相机位姿估计算法<sup>［130］</sup>。 ST⁃GCN 通过在空间和时间 2 个维度上对动作骨架序列进行建模 构建了一个综合性的时空图来提取时空特征 该网络不仅考虑了动作在空间上的分布 还分析了动作在时间上的变化网络还集成了通道注意力模块 这使得模型能够更加精准地识别和关注重要的特征并减少对不重要特征的干扰 这种增强的特征提取能力使得在动作识别任务中的表现显著提升 相关结果见图17。 针对相机位姿估计的挑战，开发了一种基于优化的新型算法 该算法首先在世界坐标系中设置了三维虚拟控制点 然后利用相机模型计算这些虚拟控制点在二维图像中的像素坐标，从而形成了 坐标点对 随后 通过应用POSIT 算法处理这些点对数据，得出相对精确的相机位姿；最后，使用高斯⁃牛顿法对控制点之间的距离进行进一步优化 从而提高了相机位姿估计的精度和可靠性。

3） 提出一种结合 OpenPose、TCN 网络与角向量计算的三维人体姿态识别方法<sup>［131］</sup>。 该方法使用 OpenPose<sup>［132］</sup>完成初始二维人体姿态识别，使<sub>用 网络</sub>［133］<sub>对二维人体进行进一步处理 以</sub>消除时序抖动并生成平滑的动作序列 此外 提出了一种基于通道冗余的人体姿态模型压缩方法 旨在显著提升人体姿态识别模型的检测速度该方法分析了压缩模型参数中通道冗余的可行性 并设计了算法检测模型中的冗余通道 以加快模型的推理速度

提出一种多头注意力残差网络和卷积双向长短期记忆双注意力网络（DAtt CBLSTM）模型<sup>［134］</sup>。 该模型以语谱图作为<sub>输入 结合残差网络</sub> ［135］ <sub>和多头注意力</sub>机制 以增强对语谱信息的识别能力 从而有效避免关键情感特征的丢失 为此 提出了卷积双向长短期记忆双注意力网络 模型在这个模型中 由于 网络在处理序列问题时可能导致梯度消失的问题 因此 引入了双向长短期记忆网络 它能有效处理时序特征。 通过将 Bi LSTM 集成到 MHAtt网络中 使得模型能够准确识别时序特征，避免梯度消失问题的发生。

![](images/dba9ebf305b8d36872e54d77ee466e49509cfcb0340c5e8a9e810a195e885b31.jpg)

![](images/4b60ca900cb1305061d3f67257bf6eacfa858966fe916e325839d83319967478.jpg)

![](images/adf3a013a37177e7345782c672bf30dfba9cdd4947b29b8310aefdef2e89079e.jpg)

(a) 抬手  
![](images/476199e7629977977d2236e65ea71ff9d1257ba8f70b7c3712c44fbaaa9c4209.jpg)

![](images/66d062850f9b3733b4db4bc0b36fbf9a7642b23f3bf295ef5d4c3621d712e09a.jpg)

![](images/e6d013c5c65104e71d24641c9da1468ff2402257384d7f90eb0823a67da1b412.jpg)

![](images/848f4999ff3e5bfaab4edac91138ab4101cf73ee9093d4fa8c82f247d312cb8b.jpg)

(b) 理胡须  
![](images/692e2802d31c991db3e242f27da1998a50a66e2723b78442a6cdadd151b9f9fa.jpg)

![](images/bb972daaa893a9be3b63bda556da6e450756ba2e58d05acf5b573546dba2334a.jpg)

![](images/85c1d823d098044badaa5e1cface180b8f0a9453477332ac45755220e4c8c31b.jpg)

(c) 转身  
![](images/3a26375a25bfc4093672287b66d56ae102aaa653605f2f02da7e318039ae1863.jpg)

![](images/e28d4d2e30bc219bdab0d50a20723b19c41eef6cd6937e572424c6ee9ca93461.jpg)

![](images/4b01685d360dc7650d7f872546a72b54d1ddec8ba06e784decb749ab68b8e724.jpg)

(d) 右踢腿  
![](images/22e618fcb01adc921df001fb953d4d565a989251942feb8ab6c59a9535a61e20.jpg)  
(e) 左踢腿  
图17 动作识别结果  
Fig． 17 Motion recognition results

![](images/28cfbdd6258be7ebe4b6a7e5d4d5a77de9207645d9c836dd7f705de86fcae8be.jpg)

## 5� 3 图像卡通化方法

提出一种 Multi⁃Class U⁃GAT⁃IT 人脸图像卡

通化方法<sup>［136］</sup>，网络结构如图18 所示。

![](images/4856e73ef06e35bd3cfcee6816a4208903f8fb07739c94793420d24384faf3c4.jpg)  
图 18 U⁃GAT⁃IT 网络结构  
Fig. 18 U-GAT-IT network architecture

首先 在模型中使用自编码器与类别标签提取图像的类别特征 并将其与 生成的风格特征融合 以完成多类别多风格的图像转换其次 引入 个堆叠的上 下采样卷积块 用于增强模型的特征提取和重构能力；最后，受到 Ada⁃归一化函数的启发 提出了归一化函数，并将其应用于特征融合模块中，旨在确保生成的卡通图像能够更好地保留输入图像的语义内容和人脸身份特征。

## 6 结语

自 世纪 年代起 本项目组开始积极从事文物数字化保护领域的研究 近年来 项目组的研究重点包括文物的全自动数字化建模 古人面貌复原与种族识别 文物虚拟修复与复原 智能博物馆建设 以及戏曲的虚拟智能展演等方面这些研究成果已经在多个文物保护机构和考古现场得到了广泛推广和应用

随着人工智能 虚拟现实 增强现实等技术的不断发展，文化遗产数字化技术正在逐步改变传统的文物保护与展示方式 文物三维建模与虚拟修复技术 特别是在高损坏或不完整文物的修复和重建方面 未来有望实现更加高效和精准的突破 通过应用深度学习技术 结合图像 点云和文本等多模态信息，不仅能够提升文物修复的精度，还能在展示过程中更好地呈现文物的历史与文化内涵 此外 智能化的智慧博物馆系统将逐步从单一的数字展示向更加沉浸式 个性化的用户体验转型 虚拟现实与增强现实技术的发展将为观众提供全新的互动体验 使其能够身临其境地感受历史文化的魅力 然而 随着数字化文物的增多，如何确保这些数字资产的长期存储与安全性，以及如何通过区块链等技术保障其版权 真实性和不可篡改性，成为亟待解决的重大挑战。 与此同时 如何推动技术与文化遗产保护的深度融合也需要跨学科的合作和创新，才能实现更加广泛的文化传承与传播。 未来，文化遗产数字化的发展不仅能够为文物的保护提供更加科学 可持续的方案，还将推动数字技术与传统文化的有机融合，为全球文物保护与文化传承开辟更加广阔的前景。

## 参考文献

［1］ LUTZKE P， KÜHMSTEDT P， NOTNI G． Measuringerror compensation on three⁃dimensional scans oftranslucent objects ［ J］． Optical Engineering， 2011，50（6）： 063601．

［2］ O’ TOOLE M， ACHAR S， NARASIMHAN S G， etal． Homogeneous codes for energy⁃efficient illumina⁃tion and imaging［J］． ACM Transactions on Graphics，2015， 34（4）： 1⁃13．

［3］ KOBAYASHI T， HIGO T， YAMASAKI M， et al． Ac⁃curate and practical 3D measurement for translucentobjects by dashed lines and complementary gray codeprojection［ C］ ∥2015 International Conference on 3DVision． Lyon： IEEE， 2015： 189⁃197．

[4] CHIBA N. HASHIMOTO K. Ultra-fast multi-scale shapeestimation of light transport matrix for complex light re⁃flection objects［C］∥2018 IEEE International Conferenceon Robotics and Automation （ICRA）． Brisbane： IEEE，2018： 6147⁃6152．

［5］ ZHAO H J， XU Y， JIANG H Z， et al． 3D shape meas⁃urement in the presence of strong interreflections by epi⁃polar imaging and regional fringe projection［J］． OpticsExpress， 2018， 26（6）： 7117⁃7131

［6］ XU Y， ZHAO H J， JIANG H Z， et al． High⁃accuracy3D shape measurement of translucent objects by fringeprojection profilometry［J］． Optics Express， 2019， 27（13）： 18421⁃18434．

[7] QI Z S, WANG Z, HUANG J H, et al. Micro-frequency shifting projection technique for inter⁃reflection removal［J］． Optics Express， 2019， 27（20）： 28293⁃ 28312.

［8］ JIANG H Z， ZHAI H J， XU Y， et al． 3D shape measurement of translucent objects based on Fourier singlepixel imaging in projector⁃camera system ［ J］． Optics

Express， 2019， 27（23）： 33564⁃33574．

［9］ JIANG H Z， YANG Q Y， LI X D， et al． 3D shapemeasurement in the presence of strong interreflectionsby using single⁃pixel imaging in a camera⁃projectorsystem［ J］． Optics Express， 2021， 29 （ 3 ）： 3609⁃3620．

［10］ JIANG H Z， LI Y X， ZHAO H J， et al． Parallel sin⁃gle⁃pixel imaging： A general method for direct⁃globalseparation and 3D shape reconstruction under strongglobal illumination［ J］． International Journal of Com⁃puter Vision， 2021， 129（4）： 1060⁃1086．

［11］ LI Y X， ZHAO H J， JIANG H Z， et al． Projectiveparallel single⁃pixel imaging to overcome global illumi⁃nation in 3D structure light scanning ［ M ］ ∥ LectureNotes in Computer Science． Cham： Springer NatureSwitzerland， 2022： 489⁃504．

［12］ DIZEU F B D， BOISVERT J， DROUIN M A， et al．Frequency shift method： A technique for 3⁃D shape ac⁃quisition in the presence of strong interreflections［ J］ ．IEEE Transactions on Instrumentation and Measure-ment， 2022， 71： 7004919．

［13 ］ DING D L， SUN J H． 3⁃D shape measurement oftranslucent objects based on fringe projection ［ J ］．IEEE Sensors Journal， 2024， 24（3）： 3172⁃3179

［14］ MINKOV E， KAHANOV K， KUFLIK T． Graph⁃basedrecommendation integrating rating history and domainknowledge： Application to on⁃site guidance of museumvisitors［ J］ ． Journal of the Association for InformationScience and Technology， 2017， 68（8）： 1911⁃1924．

刘绍南 杨鸿波 侯霞 文物知识图谱的构建与应用探讨［J］． 中国博物馆， 2019，36（4）：118⁃125．

［16］ YOON S A， ELINICH K， WANG J， et al． Using aug⁃mented reality and knowledge⁃building scaffolds to im⁃prove learning in a science museum［ J］． InternationalJournal of Computer⁃Supported Collaborative Learning，2012， 7（4）： 519⁃541

［17］ BORDES A， USUNIER N， GARCIA⁃DURÁN A， etal． Translating embeddings for modeling multi⁃rela⁃tional data［C］∥Proceedings of the 26th InternationalConference on Neural Information Processing Systems．Lake Tahoe， Nevada： Curran Associates Inc， 2013：2787⁃2795．

［18］ WANG Z， ZHANG J W， FENG J L， et al． Knowledgegraph embedding by translating on hyperplanes［ C］ ∥Proceedings of the Twenty⁃Eighth AAAI Conference onArtificial Intelligence． Québec： AAAI， 2014： 1112⁃1119．

［19］ JI G L， HE S Z， XU L H， et al． Knowledge graph

embedding via dynamic mapping matrix ［ C ］ ∥ Proceedings of the 53rd Annual Meeting of the Association for Computational Linguistics and the 7th International Joint Conference on Natural Language Processing （ Volume 1： Long Papers）． Beijing： Association for Computational Linguistics， 2015： 687⁃696．

［20］ XIE R B， LIU Z Y， JIA J， et al． Representationlearning of knowledge graphs with entity descriptions［C］ ∥Proceedings of the Thirtieth AAAI Conferenceon Artificial Intelligence． Phoenix：ACM， 2016：2659⁃2665．

［21］ LENAT D B． CYC： A large⁃scale investment in knowl⁃edge infrastructure［J］． Communications of the ACM，1995， 38（11）：33⁃38．

［22］ MILLER G A． WordNet： A Lexical Database for Eng⁃lish［J］． Communications of the ACM， 1995， 38（11）：39⁃41．

［23］ BIZER C， LEHMANN J， KOBILAROV G， et al． DB⁃pedia⁃A crystallization point for the Web of Data［ J］．Journal of Web Semantics, 2009, 7(3) : 154-165.

［24］ REBELE T， SUCHANEK F， HOFFART J， et al． YA⁃GO： A multilingual knowledge base from wikipedia，wordnet， and geonames［ M］ ∥Lecture Notes in Com⁃puter Science． Cham： Springer International Publish⁃ing， 2016： 177⁃185．

［25］ NAVIGLI R， PONZETTO S P． Babel Net： Building avery large multilingual semantic network ［ C］ ∥ ACL2010：In Proceedings of the 48th Annual Meeting of theAssociation for Computational Linguistics． Uppsala：ACL， 2010：216⁃225．

［26］ XU B， XU Y， LIANG J Q， et al． CN⁃DBpedia： Anever⁃ending Chinese knowledge extraction system［C］∥International Conference on Industrial， Engineeringand Other Applications of Applied Intelligent Systems．Cham： Springer， 2017： 428⁃438．

［27］ XU B， XU Y， LIANG J， et al． Advances in artificialintelligence： From theory to practice ［M］． Arras： Sp⁃inger， 2017．

［28］ WANG Q， MAO Z D， WANG B， et al． Knowledgegraph embedding： A survey of approaches and applica⁃tions［J］． IEEE Transactions on Knowledge and DataEngineering， 2017， 29（12）： 2724⁃2743．

［29］ JI S X， PAN S R， CAMBRIA E， et al． A survey onknowledge graphs： Representation， acquisition， andapplications ［ J］． IEEE Transactions on Neural Net⁃works and Learning Systems， 2022， 33（2）： 494⁃514．

［30］ HOFFART J， SUCHANEK F M， BERBERICH K， etal． YAGO2： A spatially and temporally enhanced

knowledge base from Wikipedia［ J］ ． Artificial Intelli⁃gence， 2013， 194： 28⁃61．

［31］ DONG X， GABRILOVICH E， HEITZ G， et al． Knowl⁃edge vault： A web⁃scale approach to probabilisticknowledge fusion ［ C］ ∥ Proceedings of the 20th ACMSIGKDD International Conference on Knowledge Dis⁃covery and Data Mining． New York：ACM， 2014： 601⁃610．

［32］ WU W T， LI H S， WANG H X， et al． Probase： aprobabilistic taxonomy for text understanding ［ C ］ ∥Proceedings of the 2012 ACM SIGMOD InternationalConference on Management of Data． Scottsdale：ACM，2012： 481⁃492

［33］ LIANG J Q， XIAO Y H， WANG H X， et al． Probase ＋ ：Inferring missing links in conceptual taxonomies ［ J］．IEEE Transactions on Knowledge and Data Engineer⁃ing， 2017， 29（6）： 1281⁃1295．

［34］ LIN J J， ZHAO Y Z， HUANG W Y， et al． Domainknowledge graph⁃based research progress of knowledgerepresentation ［ J ］． Neural Computing and Applica⁃tions， 2021， 33（2）： 681⁃690．

［35］ DWORSCHAK F， KÜGLER P， SCHLEICH B， et al．Integrating the mechanical domain into seed approach［J］． Proceedings of the Design Society： InternationalConference on Engineering Design， 2019， 1 （ 1 ）：2587⁃2596．

徐增林 盛泳潘 贺丽荣 等 知识图谱技术综述［J］． 电子科技大学学报， 2016，45（4）：589⁃606．XU Z L， SHENG Y P， HE L R， et al． Review onknowledge graph techniques ［J］． Journal of Universityof Electronic Science and Technology of China， 2016，45（4）：589⁃606．

［37］ DE BOER V， WIELEMAKER J， VAN GENT J， et al．Amsterdam museum linked open data ［ J］． SemanticWeb， 2013， 4（3）： 237⁃243．

［38］ 闫晓创． 欧洲文化遗产资源的在线整合实践研究［J］． 中国档案，2017（4）：74⁃75．

［39］ 张加万． 敦煌文物数字化保护传承技术［J］． 敦煌研究， 2017（1）： 7⁃8．

张娜 文物知识图谱构建关键技术研究与应用［D］． 杭州：浙江大学， 2019．

［41］ 刘峤，李杨，段宏，等． 知识图谱构建技术综述［J］．计算机研究与发展，2016，53（3）：582⁃600LIU Q， LI Y， DUAN H， et al． Knowledge graph con⁃struction techniques ［ J ］． Journal of Computer Re⁃search and Development， 2016，53（3）：582⁃600．

［42］ SUNDHEIM B M． Named entity task definition， version 2� 1［C］∥The Sixth Message Understanding Con⁃

ference（MUC⁃6）． Maryland： ACM， 1995： 317⁃332．

［43］ CHINCHOR N， ROBINSON P． MUC⁃7 named entitytask definition［C］∥Proceedings of the 7th Conferenceon Message Understanding． Virginia： ACM， 1997： 1⁃21．

［44］ 曾平． 基于文本特征学习的知识图谱构建技术研究［D］． 长沙： 国防科技大学， 2018．

［45］ 张敏． 面向文物领域的知识图谱构建技术研究［D］． 西安：西北大学， 2021．

［46］ ZHANG M， GENG G H， CHEN J． Semi⁃supervised bidirectional long short⁃term memoryand conditional random fields model for named⁃entity recognition using embeddings from language models representations［J］． Entropy， 2020， 22（2）： 252

［47］ PETERS M E， NEUMANN M， IYYER M， et al． Deepcontextualized word representations ［ EB／OL］． （2018⁃02⁃15 ） ［ 2024⁃05⁃24 ］． http： ∥ arxiv． org／abs／1802� 05365．

［48］ HUANG Z H， XU W， YU K． Bidirectional LSTM⁃CRF models for sequence tagging ［ EB／ OL］． （ 2015⁃08⁃09 ） ［ 2024⁃05⁃24 ］． http： ∥ arxiv． org／abs／1508� 01991．

［49］ LAFFERTY J， MCCALLUM A， PEREIRA F． Conditional random fields： Probabilistic models for segmenting and labeling sequence data ［ C］ ∥ Proceedings of the Eighteenth International Conference on Machine Learning． San Francisco：Morgan Kaufmann Publishers Inc． 2001：282⁃289．

［50］ ZHANG M， GENG G H． Capsule networks with wordattention dynamic routing for cultural relics relation extraction［J］． IEEE Access， 2020， 8： 94236⁃94244．

［51］ ZHANG M， GENG G H， ZENG S， et al． Knowledgegraph completion for the Chinese text of cultural relicsbased on bidirectional encoder representations fromtransformers with entity⁃type information［J］． Entropy，2020， 22（10）： 1168

［52］ ZENG S， GENG G H， GAO H J， et al． A novel ge⁃ometry image to accurately represent a surface by pre⁃serving mesh topology［ J］． Scientific Reports， 2021，11：22573.

［53］ ZENG S， GENG G H， ZHOU M Q． Automatic repre⁃sentative view selection of a 3D cultural relic usingdepth variation entropy and depth distribution entropy［J］． Entropy， 2021， 23（12）： 1561．

［54］ MARK B， OTFRIED C， MARC K， et al． Computa⁃tional geometry algorithms and applications［ M］． Ber⁃lin： Spinger， 2008．

［55］ 曾升． 三维模型知识抽取与表示方法研究［D］． 西

安：西北大学． 2022

［56］ 耿国华， 冯龙， 李康， 等． 秦陵文物数字化及虚拟复原研究综述［J］． 西北大学学报（自然科学版），2021， 51（5）： 709⁃721．GENG G H， FENG L， LI K， et al． A literature reviewon the digitization and virtual restoration of cultural rel⁃ics in the Mausoleum of Emperor Qinshihuang ［ J］．Journal of Northwest University （ Natural Science Edi⁃tion）， 2021，51（5）：710⁃721．

［57］ 王飘， 耿国华， 杨稳， 等． 结合表面纹理与断裂轮廓的碎片拼接方法［J］． 计算机工程， 2019， 45（2）： 315⁃320．WANG P， GENG G H， YANG W， et al． Fragmentsplicing method combined with surface texture andfracture contour ［ J］． Computer Engineering． 2019，45（2）：315⁃320．

袁洁 周明全 耿国华 等 基于轮廓线双向距离场的文物碎片拼接算法［J］． 计算机工程， 2018，44（6）： 207⁃212．YUAN J， ZHOU M Q， GENG G H， et al． Heritagedebris splicing algorithm based on contour line two⁃waydistance field ［ J］． Computer Engineering． 2018， 44（6）： 207⁃212．

［59］ 周蓬勃， 李姬俊男， 税午阳． 基于断裂面匹配的破碎文物的虚拟修复方法 系统仿真学报26（9）：2176⁃2179ZHOU P B， LIJI J N， SHUI W Y． Virtual restorationof broken artifacts based on fracture surface ［J］． Jour⁃nal of System Simulation， 2014， 26（9）：2176⁃2179．

高宏娟 文物碎块精细分类与多碎块拼接方法研究［D］． 西安：西北大学， 2021．

［61］ HUANG R， HONG D F， XU Y S， et al． Multi⁃scalelocal context embedding for LiDAR point cloud classifi⁃cation［J］． IEEE Geoscience and Remote Sensing Let⁃ters， 2020， 17（4）： 721⁃725．

［62］ LIU J， CAO X， ZHANG P C， et al． AMS⁃net： An at⁃tention⁃based multi⁃scale network for classification of3D terracotta warrior fragments［ J］． Remote Sensing，2021, 13(18):3713.

［63］ WANG H F， ZHANG Y M， LIU W Q， et al． A novelGCN⁃based point cloud classification model robust topose variances［ J］． Pattern Recognition， 2022， 121：108251．

［64］ YANG M M， CHEN J J， VELIPASALAR S． Crossmodality feature fusion network for few⁃shot 3D point cloud classification ［ C ］ ∥ 2023 IEEE／CVF Winter Conference on Applications of Computer Vision (WACV). Waikoloa· JEEE. 2023: 653-662.

［65］ 周明全， 褚彤， 耿国华， 等． 结构与纹理融合的三维文物孔洞修复方法［J］． 光学精密工程， 2022， 30（8）： 894⁃907．ZHOU M Q， CHU T， GENG G H， et al． Three⁃dimen⁃sional cultural relic hole repair method combiningstructure and texture ［ J］． Optics and Precision Engi⁃neering， 2022， 30（8）：894⁃907．

魏明强 陈红华 孙杨杏 等 破损文物数字化修复 以中国出土青铜器为例 计算机辅助设计与图形学学报， 2021， 33（5）：789⁃797．WEI M Q， CHEN H H， SUN Y X， et al． Digital res⁃toration of damaged cultural relics： A case study onChinese unearthed bronzes ［ J］． Journal of Computer⁃Aided Design ＆ Computer Graphics， 2021， 33 （5）：789-797.

王乐乐 虚拟修复技术在石造像文物保护中的应用［J］． 北方文物， 2021（4）：64⁃68．WANG L L． Digitalized restoration technique appliedin protection of the stone statues［J］． Northern CulturalRelics, 2021 (4) :64-68.

［68］ 张豪远， 徐丹， 罗海妮， 等． 基于边缘重建的多尺度壁画修复方法 ［ J］． 图学学报， 2021， 42 （4）：590⁃598．ZHANG H Y， XU D， LUO H N， et al． Multi⁃scalemural restoration method based on edge reconstruction［J］． Journal of Graphics， 2021， 42（4）：590⁃598．

［69］ HOU M L， YANG S， HU Y G， et al． A novel methodfor the virtual restoration of cultural relics based on a3D fine model［J］． Dyna， 2015， 90（3）：307⁃313．

［70］ GAO H J， GENG G H， ZENG S． Approach for 3Dcultural relic classification based on a low⁃dimensionaldescriptor and unsupervised learning ［ J ］． Entropy，2020， 22（11）： 1290

高宏娟 耿国华 王飘 基于关键点特征描述子的三维文物碎片重组 计算机辅助设计与图形学学报， 2019， 31（3）： 393⁃399．GAO H J， GENG G H， WANG P． 3D archaeologicalfragment reassembly based on feature descriptors of keypoints［J］． Journal of Computer⁃Aided Design ＆ Com⁃puter Graphics，2019， 31（3）：393⁃399．

王毅 李晓梦 耿国华 等 基于直觉模糊熵的混合粒子群优化算法［ J］． 电子学报， 2021， 49（12）：2381⁃2389．WANG Y， LI X M， GENG G H， et al． Hybrid parti⁃cle swarm optimization algorithm based on intuitionisticfuzzy entropy ［ J］． Acta Electronica Sinica， 2021，49（12）：2381⁃2389．

王毅 基于混沌反向学习的鲸鱼优化的破损佣体碎

片配准方法：中国， 202110220089� 2 ［ P］． 2024⁃03⁃29．

［74］ 耿国华． 基于多尺度和折叠结构的兵马俑点云的形状补全方法及系统：中国， 202110259051� 6 ［ P］．2021⁃03⁃09．

［75］ 吉晓瑶． 基于深度学习的兵马俑点云降采样及形状补全方法研究［D］． 西安：西北大学， 2021

耿国华 薛米妍 周蓬勃 等 基于对比学习与多尺度结合的陶瓷显微图像分类方法［J］． 西北大学学报（自然科学版）， 2021， 51（5）： 734⁃741．GENG G H， XUE M Y， ZHOU P B， et al． Ceramicmicroscopic image classification based on the combina⁃tion of contrastive learning and multi⁃scale methods［J］． Journal of Northwest University（ Natural ScienceEdition），2021，51（5）： 734⁃741．

［77］ HU Y， GENG G H， LI K， et al． Self⁃supervised seg⁃mentation for terracotta warrior point cloud （EGG⁃net）［J］． IEEE Access， 2022， 10： 12374⁃12384．

［78］ ISCAN， MEHMET Y， RICHARD P， et al． Forensicanalysis of the skull［M］． New York： Wiley， 1993．

［79］ WILKINSON C． Forensic facial reconstruction ［ M］．Cambridge： Cambridge University Press， 2004

［80］ 周明全， 耿国华， 李康， 等． 颅面形态信息学［M］北京： 科学出版社， 2016．

［81］ CLAES P， VANDERMEULEN D， DE GREEF S， etal． Computerized craniofacial reconstruction： Concep⁃tual framework and review［J］． Forensic Science Inter⁃national， 2010， 201（1／2／3）： 138⁃145．

［82］ SHUI W Y， ZHANG Y M， WU X J， et al． A comput⁃erized facial approximation method for archaic humansbased on dense facial soft tissue thickness depths［ J］．Archaeological and Anthropological Sciences， 2021，13（11）： 186．

［83］ KÄHLER K， HABER J， SEIDEL H P． Reanimatingthe dead： Reconstruction of expressive faces from skulldata［ J］． ACM Transactions on Graphics， 2003， 22（3）： 554⁃561．

[84] VANEZIS P. VANEZIS M. MCCOMBE G. et al. Facial reconstruction using 3⁃D computer graphics ［ J］． Forensic Science International. 2000. 108 (2) : 81- 95．

［85］ QUATREHOMME G， COTIN S， SUBSOL G， et al． A fully three⁃dimensional method for facial reconstruction based on deformable models[ I]. Journal of Forensic Sciences, 1997, 42(4) : 649-652

[86] VANDERMEULEN D, CLAES P, LOECKX D, et al. Computerized craniofacial reconstruction using CT⁃derived implicit surface representations ［ J ］． Forensic

Science International， 2006， 159 （ Suppl 1 ）： S164⁃S174．

［87］ PEI Y R， ZHA H B， YUAN Z B． The craniofacial re⁃construction from the local structural diversity of skulls［J ］． Computer Graphics Forum， 2008， 27 （ 7 ）：1711⁃1718．

［88］ DENG Q Q， ZHOU M Q， SHUI W Y， et al． A novelskull registration based on global and local deforma⁃tions for craniofacial reconstruction［ J］． Forensic Sci⁃ence International， 2011， 208（1／2／3）： 95⁃102．

［89］ CLAES P， VANDERMEULEN D， DE GREEF S， etal． Bayesian estimation of optimal craniofacial recon⁃structions［ J］． Forensic Science International， 2010，201（1／2／3）： 146⁃152

［90］ BERAR M， DESVIGNES M， BAILLY G， et al． 3Dstatistical facial reconstruction ［ C ］ ∥ Proceedings ofthe 4th International Symposium on Image and SignalProcessing and Analysis． Zagreb： IEEE， 2005： 365⁃370．

王琳 赵俊莉 黄瑞坤 等 颅面的径向曲线统计复原模型［J］． 光学精密工程， 2020， 28（12）：2729⁃2736．WANG L， ZHAO J L， HUANG R K， et al． Craniofa⁃cial statistical reconstructionby radial curves［ J］ ． Op⁃tics and Precision Engineering， 2020， 28（12）：2729⁃2736．

[92] BERAR M, TILOTTA F M, GLAUNÈS J A, et al.Craniofacial reconstruction as a prediction problem u⁃sing a Latent Root Regression model［J］． Forensic Sci⁃ence International， 2011， 210（1／2／3）： 228⁃236．

［93］ PAYSAN P， LÜTHI M， ALBRECHT T， et al． Facereconstruction from skull shapes and physical attributes［M］ ∥ Lecture Notes in Computer Science． Berlin：Springer Berlin Heidelberg， 2009： 232⁃241．

［94］ HUANG D H， DUAN F Q， DENG Q Q， et al． Face reconstruction from skull based on partial least squares regression［C］∥2011 Seventh International Conference on Computational Intelligence and Security． Sanya： IEEE， 2011： 1118⁃1121．

［95］ LI Y， CHANG L， QIAO X J， et al． Craniofacial re⁃construction based on least square support vector re⁃gression［C］∥2014 IEEE International Conference onSystems， Man， and Cybernetics （ SMC）． San Diego：IEEE， 2014： 1147⁃1151．

[96] DENG O O, ZHOU M O. WU Z K. et al. A regional method for craniofacial reconstruction based on coordinate adjustments and a new fusion strategy［J］． Forensic Science International. 2016. 259. 19-31.

［97］ MADSEN D， LÜTHI M， SCHNEIDER A， et al． Prob⁃abilistic joint face⁃skull modelling for facial reconstruc⁃tion［ C］ ∥2018 IEEE／ CVF Conference on ComputerVision and Pattern Recognition． Salt Lake City：IEEE， 2018： 5295⁃5303．

［98］ 陈仲晗， 赵俊莉，于晗， 等． 基于测地回归模型的颅面复原［J］． 计算机辅助设计与图形学学报，2021， 33（3）：395⁃404．CHEN Z H， ZHAO J L， YU H， et al． Craniofacial re⁃construction based on geodesic regression model ［ J］．Journal of Computer⁃Aided Design ＆ Computer Graph⁃ics， 2021， 33（3）：395⁃404．

［99］ 杨稳， 周明全， 耿国华， 等． 基于视图特征和形状特征融合的颅骨身份识别方法［J］． 激光与光电子学进展， 2023， 60（10）： 138⁃146．YANG W， ZHOU M Q， GENG G H． et al． Skull i⁃dentification method based on fusion of view and shapefeatures［ J］． Laser ＆ Optoelectronics Progress， 2023，60（10）：138⁃146．

杨稳 周明全 张向葵 等 基于分层优化策略的颅骨点云配准算法［J］． 光学学报， 2020， 40（6）：121⁃133．YANG W, ZHOU M O. ZHANG X K. et al. Skullpoint cloud registration algorithm based on hierarchi⁃cal optimization strategy ［ J ］ ． Acta Optica Sinica，2020， 40（6）： 121⁃133．

［ 101 ］ CHAKRABORTY S， DAS S． K⁃Means clusteringwith a new divergence⁃based distance metric： Con⁃vergence and performance analysis［J］． Pattern Rec⁃ognition Letters， 2017， 100： 67⁃73．

［102］ 潘章明． 一种基于 KD 树子样的自动聚类方法［J］． 计算机工程与科学， 2011， 33（1）：166⁃170．PAN Z M． An automatic clustering method using sub⁃sampling for the KD⁃tree ［ J］． Computer Engineering＆ Science， 2011， 33（1）：166⁃170．

［103］ YANG W， ZHOU M Q， LIN P Y， et al． Ancestry estimation of skull in Chinese population based on improved convolutional neural network ［ C ］ ∥ 2020 IEEE International Conference on Bioinformatics and Biomedicine (BIBM). Seoul: IEEE. 2020: 2861- 2867．

［104］ LECUN Y， BOTTOU L， BENGIO Y， et al． Gradi⁃ent⁃based learning applied to document recognition［J］． Proceedings of the IEEE， 1998， 86 （ 11 ）：2278-2324.

［105］ LIN P Y， YANG W， XIA S Y， et al． CFR⁃GAN： Agenerative model for craniofacial reconstruction［C］∥2021 IEEE International Conference on Bioinformatics

and Biomedicine （ BIBM）． Houston： IEEE， 2021：462⁃469．

［106］ 周明全，杨稳，林芃樾，等． 基于最小二乘正则相关性分析的颅骨身份识别［J］． 光学精密工程，2021，29（1）：201⁃210．ZHOU M Q， YANG W， LIN P Y， et al． Skull iden⁃tification based on least square canonical correlationanalysis ［ J ］． Optics and Precision Engineering，2021，29（1）： 201⁃210．

［107］ 李昆杰． 秦腔的艺术特色研究［J］． 戏剧之家，2019（21）：44．

［108］ KRIZHEVSKY A， SUTSKEVER I， HINTON G E．ImageNet classification with deep convolutional neu⁃ral networks ［ J ］． Communications of the ACM，2017， 60（6）： 84⁃90．

［109］ SIMONYAN K， ZISSERMAN A． Very deep convolu⁃tional networks for large⁃scale image recognition［EB／OL］． （ 2014⁃09⁃04 ） ［ 2024⁃05⁃24 ］． http： ∥ arxiv．org ／ abs／ 1409� 1556．

[110] CHEN Y, LAI Y K, LIU Y J. CartoonGAN: Genera-tive adversarial networks for photo cartoonization［ C］∥2018 IEEE／CVF Conference on Computer Visionand Pattern Recognition． Salt Lake City： IEEE，2018： 9465⁃9474

王浩童 基于隐向量控制的人脸卡通漫画风格迁移研究［D］． 成都：电子科技大学， 2021．

［112］ FANG H S， XU Y L， WANG W G， et al． Learningpose grammar to encode human body configuration for3D pose estimation ［ C］ ∥ Thirty⁃Second AAAI Con⁃ference on Artificial Intelligence． Palo Alto： AAAI，2018： 6821⁃6828．

［113］ ZHAO L， PENG X， TIAN Y， et al． Semantic graphconvolutional networks for 3D human pose regression［C］∥2019 IEEE／ CVF Conference on Computer Vi⁃sion and Pattern Recognition （CVPR）． Long Beach：IEEE， 2019： 3420⁃3430．

［114］ LI C， ZHONG Q Y， XIE D， et al． Co⁃occurrencefeature learning from skeleton data for action recogni⁃tion and detection with hierarchical aggregation［ EB／OL］． （ 2018⁃04⁃17 ） ［ 2024⁃05⁃24 ］． http： ∥ arxiv．org／abs／1804． 06055．

［115］ 白铂， 刘玉婷， 马驰骋， 等． 图神经网络［J］． 中国科学： 数学， 2020，50（3）： 367⁃384．BAI B， LIU Y T， MA C P， et al． Graph neural net⁃work ［J］． Scientia Sinica （Mathematica）． 2020， 50（3）： 367⁃384．

徐冰冰 岑科廷 黄俊杰 等 图卷积神经网络综述［J］． 计算机学报， 2020， 43（5）： 755⁃780

［117］ YAN S J， XIONG Y J， LIN D H． Spatial temporal graph convolutional networks for skeleton⁃based action recognition ［ C ］ ∥ Proceedings of the Thirty⁃second AAAI Conference on Artificial Intelligence． New Orleans：AAAI，2018：7444⁃7452．

［118］ SI C Y， CHEN W T， WANG W， et al． An attentionenhanced graph convolutional LSTM network for skel⁃eton⁃based action recognition［ C］ ∥2019 IEEE／CVFConference on Computer Vision and Pattern Recogni⁃tion （ CVPR ）． Long Beach： IEEE， 2019： 1227⁃1236．

［119］ SHI L， ZHANG Y F， CHENG J， et al． Two⁃streamadaptive graph convolutional networks for skeleton⁃based action recognition［C］ ∥2019 IEEE／ CVF Con⁃ference on Computer Vision and Pattern Recognition（CVPR）． Long Beach：IEEE， 2019： 12018⁃12027．

［120］ ZHANG P F， LAN C L， ZENG W J， et al． Seman⁃tics⁃guided neural networks for efficient skeleton⁃based human action recognition ［ C］ ∥ 2020 IEEE／CVF Conference on Computer Vision and PatternRecognition （ CVPR）． Seattle： IEEE， 2020： 1109⁃1118．

[121 ] GOODFELLOW I J. POUGET-ABADIE J. MIRZA M， et al． Generative adversarial networks［EB／OL］． (2014-06-10)[2024-05-24]. http: ∥ arxiv. org/abs/ 1406� 2661．

[122] ISOLA P, ZHU J Y, ZHOU T H, et al. Image-to-image translation with conditional adversarial networks ［C］ ∥ 2017 IEEE Conference on Computer Vision and Pattern Recognition （ CVPR）． Honolulu：IEEE， 2017： 5967⁃5976．

［123］ ZHU J Y， PARK T， ISOLA P， et al． Unpaired im⁃age⁃to⁃image translation using cycle⁃consistent adver⁃sarial networks[ C]/2017 IEEE International Con-ference on Computer Vision （ICCV）． Venice：IEEE，2017： 2242⁃2251．

［124］ LIU M Y， BREUEL T， KAUTZ J． Unsupervised im⁃age⁃to⁃image translation networks ［ EB／OL］． （ 2017⁃03⁃02 ） ［ 2024⁃05⁃24 ］． http： ∥ arxiv． org／abs／1703� 00848．

［125］ HUANG X， LIU M Y， BELONGIE S， et al． Multi⁃modal unsupervised image⁃to⁃image translation［M］∥Lecture Notes in Computer Science． Cham： SpringerInternational Publishing, 2018: 179-196

[126] MEJJATI Y A. RICHARDT C. TOMPKIN J. et al. Unsupervised attention⁃guided image to image translation［EB／OL］． （2018⁃06⁃06） ［2024⁃05⁃24］． http：∥ arxiv． org／abs／1806� 02311

［127］ CHEN Y， LAI Y K， LIU Y J． CartoonGAN： genera⁃tive adversarial networks for photo cartoonization［ C］∥2018 IEEE／ CVF Conference on Computer Visionand Pattern Recognition． Salt Lake City： IEEE，2018： 9465⁃9474．

［128］ KIM J， KIM M， KANG H， et al． U⁃GAT⁃IT： Unsu⁃pervised generative attentional networks with adaptivelayer⁃instance normalization for image⁃to⁃image trans⁃lation［EB／OL］． （2019⁃07⁃25） ［2024⁃05⁃24］． http：∥arxiv． org／abs／1907� 10830．

［129］ CHEN R F， HUANG W B， HUANG B H， et al． Re⁃using discriminators for encoding： Towards unsuper⁃vised image⁃to⁃image translation ［ C］ ∥ 2020 IEEE／CVF Conference on Computer Vision and PatternRecognition (CVPR). Seattle: IEEE, 2020: 8165-8174．

米祺 基于时空图卷积网络动作识别的研究及其在戏曲人物表演中的应用［D］． 西安：西北大学，2022．

［131］ 石兴月． 可交互增强现实关键技术研究及其在秦腔虚拟展演中的应用［D］． 西安：西北大学，

2022．

［132］ 刘喆． 基于两阶段的三维姿态估计技术的研究与应用［D］． 西安：西北大学， 2022．

［133］ CAO Z， SIMON T， WEI S H， et al． Realtime multi⁃person 2D pose estimation using part affinity fields［ C］ ∥ 2017 IEEE Conference on Computer Visionand Pattern Recognition （ CVPR）． Honolulu：IEEE，2017: 1302-1310.

［134］ BAI S J， KOLTER J Z， KOLTUN V． An empirical e⁃valuation of generic convolutional and recurrent net⁃works for sequence modeling ［ EB／OL］． （ 2018⁃03⁃04 ） ［ 2024⁃05⁃24 ］． http： ∥ arxiv． org／abs／1803� 01271．

［135］ 范力． 基于深度学习的秦腔戏曲情感分析方法研究与实现 西安 西北大学

［136］ KOONCE B． ResNet 50［ M］ ∥Convolutional NeuralNetworks with Swift for Tensorflow． Berkeley：Apress， 2021： 63⁃72．

（编 辑 李 静）

![](images/8700b9d5b9cc3665795e1a611f90527995515609ca40335f792ca98dcb4ca93f.jpg)

## 作者简介

耿国华，西北大学二级教授，博士生导师，西北大学文化遗产数字化国家地方联合工程研究中心主任。 国家教学名师，“万人计划”领军人才，国务院政府特殊津贴专家，全国优秀科技工作者，现任全国高等院校计算机基础教育研究会副会长，教育部大学计算机教学指导委员会委员，陕西省计算机教育学会理事长，获 杰出教育奖。 长期从事智能信息处理与模式识别领域的创新性研究。 主持“973”计划前期预研、国家自然科学基金重点及面上项目、国家科技支撑计划子课题、省部级重点项目等 余项。 在文化遗产数字化保护、智能信息处理方面取得多项成果，出版专著 部、发表学术论文 余篇、发明专利 项。 获国家科技进步奖、省部级科技奖项，主持获国家教学成果奖4 项。