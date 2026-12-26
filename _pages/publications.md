---
layout: archive
title: "Selected Publications"
permalink: /publications/
author_profile: true
---

<!-- {% if author.googlescholar %} -->
  You can also find my articles on <a href="{{author.googlescholar}}">my Google Scholar profile</a>.
<!-- {% endif %} -->

{% include base_path %}

<!-- CCF filter controls (dropdown) -->
<div id="ccf-filters" style="margin-bottom:1rem; display:flex; align-items:center; gap:0.75rem; flex-wrap:wrap;">
  {% comment %} build unique year list from publications {% endcomment %}
  {% assign years_csv = "" %}
  {% for post in site.publications %}
    {% assign y = post.date | default: "1900-01-01" | date: "%Y" %}
    {% unless years_csv contains y %}
      {% if years_csv == "" %}
        {% assign years_csv = y %}
      {% else %}
        {% assign years_csv = years_csv | append: "," | append: y %}
      {% endif %}
    {% endunless %}
  {% endfor %}
  {% assign years = years_csv | split: "," | sort | reverse %}

  <label for="year-filter-select">Year:</label>
  <select id="year-filter-select">
    <option value="">All</option>
    {% for y in years %}
      <option value="{{ y }}">{{ y }}</option>
    {% endfor %}
  </select>

  <label for="ccf-filter-select">CCF-tier:</label>
  <select id="ccf-filter-select">
    <option value="">All</option>
    <option value="A">CCF-A</option>
    <option value="B">CCF-B</option>
  </select>

  <a href="https://scholar.google.com/citations?user=gRSfVAUAAAAJ">Full publication list</a>
</div>

{% for post in site.publications reversed %}
  {% include archive-single.html %}
{% endfor %}

<!-- Filtering handled globally in `_includes/scripts.html` -->
