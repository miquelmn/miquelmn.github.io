---
title: "Assessing fidelity in XAI post-hoc techniques: A comparative study with ground truth explanations datasets"
date: 2024-10-01
excerpt: "An objective fidelity comparison of 16 XAI methods."
role: "Software, Visualization, Formal analysis, Writing - Original Draft"
authors:
  - "Miquel Miró-Nicolau"
  - "Antoni Jaume-i-Capó"
  - "Gabriel Moyà-Alcover"
pub_type: journal            # journal, conference or preprint
topics: [fidelity, ground-truth]   # ids from _data/topics.yml (front page grid + Papers filters)
venue: "Artificial Intelligence"
volume: "335"
pages: "104179"
doi: "10.1016/j.artint.2024.104179"
paper_url: "https://doi.org/10.1016/j.artint.2024.104179"
paper_kind: "article"   # article, preprint or paper — used in the button label
header:
  image: /assets/img/04_txuxi/0.png
  teaser: /assets/img/04_txuxi/0.png
---

The evaluation of the fidelity of eXplainable Artificial Intelligence (XAI) methods to their underlying models is a challenging task, primarily due to the absence of a ground truth for explanations. However, assessing fidelity is a necessary step for ensuring a correct XAI methodology. In this study, we conduct a fair and objective comparison of the current state-of-the-art XAI methods by introducing three novel image datasets with reliable ground truth for explanations. The primary objective of this comparison is to identify methods with low fidelity and eliminate them from further research, thereby promoting the development of more trustworthy and effective XAI techniques. Our results demonstrate that XAI methods based on the direct gradient calculation and the backpropagation of output information to input yield higher accuracy and reliability compared to methods relying on perturbation based or Class Activation Maps (CAM). However, these methods tend to generate more noisy saliency maps. These findings have significant implications for the advancement of XAI methods, enabling the elimination of erroneous explanations and fostering the development of more robust and reliable XAI.
