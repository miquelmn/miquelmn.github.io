---
title: "A comprehensive study on fidelity metrics for XAI"
date: 2025-01-01
excerpt: "A novel meta-evaluation process to verify fidelity measures."
role: "Software, Visualization, Formal analysis, Writing - Original Draft"
authors:
  - "Miquel Miró-Nicolau"
  - "Antoni Jaume-i-Capó"
  - "Gabriel Moyà-Alcover"
pub_type: journal            # journal, conference or preprint
topics: [fidelity]   # ids from _data/topics.yml (front page grid + Papers filters)
venue: "Information Processing & Management"
volume: "62"
issue: "1"
pages: "103900"
doi: "10.1016/j.ipm.2024.103900"
paper_url: "https://doi.org/10.1016/j.ipm.2024.103900"
paper_kind: "article"   # article, preprint or paper — used in the button label
header:
  image: /assets/img/05_fidelity/01.jpg
  teaser: /assets/img/05_fidelity/01.jpg
---

The use of eXplainable Artificial Intelligence (XAI) systems has introduced a set of challenges that need resolution. Herein, we focus on how to correctly select an XAI method, an open questions within the field. The inherent difficulty of this task is due to the lack of a ground truth. Several authors have proposed metrics to approximate the fidelity of different XAI methods. These metrics lack verification and have concerning disagreements. In this study, we proposed a novel methodology to verify fidelity metrics, using transparent models. These models allowed us to obtain explanations with perfect fidelity. Our proposal constitutes the first objective benchmark for these metrics, facilitating a comparison of existing proposals, and surpassing existing methods. We applied our benchmark to assess the existing fidelity metrics in two different experiments, each using public datasets comprising 52,000 images. The images from these datasets had a size a 128 by 128 pixels and were synthetic data that simplified the training process. We identified that two fidelity metrics, Faithfulness Estimate and Faithfulness Correlation, obtained the expected perfect results for linear models, showing their ability to approximate fidelity for this kind of methods. However, when present with non-linear models, as the ones most used in the state-of-the-art,all metric values, indicated a lack of fidelity, with the best one showing a 30% deviation from the expected values for perfect explanation. Our experimentation led us to conclude that the current fidelity metrics are not reliable enough to be used in real scenarios. From this finding, we deemed it necessary to development new metrics, to avoid the detected problems, and we recommend the usage of our proposal as a benchmark within the scientific community to address these limitations.
