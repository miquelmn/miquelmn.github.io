---
title: News
permalink: /posts/
layout: single
classes: wide
---

{% include doc-rows.html items=site.posts num="date" %}

{% assign media = site.data.media | sort: "date" | reverse %}
{% if media.size > 0 %}
<h2>In the media</h2>
<p class="media-intro">Press, radio and television.</p>
{% include media-rows.html items=media %}
{% endif %}
