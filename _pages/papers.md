---
title: Papers
permalink: /papers/
layout: single
classes: wide
---

{% assign papers = site.papers | sort: "date" | reverse %}
{% include doc-rows.html items=papers %}
