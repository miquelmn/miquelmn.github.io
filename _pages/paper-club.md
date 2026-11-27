---
title: "Paper Reading Club"
permalink: /paper-club/
layout: single
author_profile: false
classes: wide
---

Our research group meet regularly to read and discuss a recent paper. Read the paper before the session; whoever presents walks us through the main ideas, and then we discuss them together.

{% assign sessions = site.data.paper_club | sort: "date" %}
{% assign today = site.time | date: "%Y-%m-%d" %}
{% assign upcoming = "" | split: "" %}
{% assign past = "" | split: "" %}
{% for s in sessions %}
  {% assign d = s.date | date: "%Y-%m-%d" %}
  {% if d >= today %}
    {% assign upcoming = upcoming | push: s %}
  {% else %}
    {% assign past = past | push: s %}
  {% endif %}
{% endfor %}

<div class="paper-club">

{% if upcoming.size > 0 %}
  {% include paper-club-next.html session=upcoming.first %}

  {% if upcoming.size > 1 %}
  <h2 class="paper-club-heading">Upcoming</h2>
  {% assign later = upcoming | slice: 1, upcoming.size %}
  {% include paper-club-rows.html sessions=later %}
  {% endif %}
{% else %}
  <p class="paper-club-empty">No upcoming session scheduled yet. Stay tuned!</p>
{% endif %}

{% if past.size > 0 %}
  <h2 class="paper-club-heading">Past sessions</h2>
  {% assign past = past | reverse %}
  {% include paper-club-rows.html sessions=past %}
{% endif %}

</div>
