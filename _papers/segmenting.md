---
title: "Improving concave point detection to better segment overlapped objects in images"
date: 2023-08-14
excerpt: "New method for the segmentation of cell clusters"
role: "Software, Visualization, Formal analysis, Writing - Original Draft"
authors:
  - "Miquel Miró-Nicolau"
  - "Gabriel Moyà-Alcover"
  - "Manuel González-Hidalgo"
  - "Antoni Jaume-i-Capó"
pub_type: journal            # journal, conference or preprint
topics: [medical-imaging]   # ids from _data/topics.yml (front page grid + Papers filters)
venue: "Multimedia Tools and Applications"
volume: "83"
pages: "24339–24359"
doi: "10.1007/s11042-023-15382-1"
arxiv: "2008.00997"
paper_url: "https://doi.org/10.1007/s11042-023-15382-1"
paper_kind: "article"   # article, preprint or paper — used in the button label
header:
  image: /assets/img/01_segmenting/miace.jpg
  teaser: /assets/img/01_segmenting/miace.jpg
gallery:
  - url: /assets/img/01_segmenting/1.png
    image_path: assets/img/01_segmenting/1.png
  - url: /assets/img/01_segmenting/2.png
    image_path: assets/img/01_segmenting/2.png
  - url: /assets/img/01_segmenting/3.png
    image_path: assets/img/01_segmenting/3.png
---

In this paper we propose a method to detect concave points as a first step to segment overlapped objects on images. Given an image of an object cluster we compute the curvature on each point of its contour. Then, we select regions with the highest probability to contain an interest point, that is, regions with higher curvature. Finally we obtain an interest point from each region and we classify them between convex and concave. In order to evaluate the quality of the concave point detection algorithm we constructed a synthetic dataset to simulate overlapping objects, providing the position of the concave points as a ground truth. As a case study, the performance of a well-known application is evaluated, such as the splitting of overlapped cells in images of peripheral blood smears samples of patients with sickle cell anaemia. We used the proposed method to detect the concave points in clusters of cells and then we separate this clusters by ellipse fitting. Experimentally we demonstrate that our proposal has a better performance than the state-of-the-art. 

{% include gallery caption="Visual explanation of the method, more in the link." %}
