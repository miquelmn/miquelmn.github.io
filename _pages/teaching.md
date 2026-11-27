---
title: "Teaching"
permalink: /teaching/
layout: single
author_profile: false
classes: wide
---

I teach in the Department of Mathematics and Computer Science at the Universitat de les Illes Balears, in the Artificial Intelligence and Computer Science area.

<div class="teaching-wrap">

{% assign current = site.data.courses | where: "current", true %}
{% assign previous = site.data.courses | where_exp: "c", "c.current != true" %}

<section class="course-block">
  <header class="course-block__head">
    <h2 class="course-block__title">Courses</h2>
    <p class="course-block__meta">Currently teaching · {{ current.size }} subjects</p>
  </header>
  {% include course-rows.html courses=current %}

  {% if previous.size > 0 %}
  <h3 class="rows-subhead">Previously</h3>
  {% include course-rows.html courses=previous %}
  {% endif %}
</section>

<h2 class="teaching-materials-head">Lecture materials</h2>

{% assign groups = site.teaching | group_by: "course" %}
{% for course in groups %}
  {% assign items = course.items | sort: "date" %}
  <section class="course-block">
    <header class="course-block__head">
      <h3 class="course-block__title course-block__title--small">
        {% if items.first.course_url %}
          <a href="{{ items.first.course_url | relative_url }}">{{ course.name }}</a>
        {% else %}
          {{ course.name }}
        {% endif %}
      </h3>
      <p class="course-block__meta">{{ items.first.semester }} · {{ items.size }} lectures</p>
    </header>
    {% include lecture-rows.html items=items %}
  </section>
{% endfor %}

</div>
