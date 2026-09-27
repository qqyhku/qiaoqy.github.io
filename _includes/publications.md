<h2 id="publications">Publications &amp; Patents</h2>
<p class="publication-intro">Latest work first. See <a href="{{ site.google_scholar }}">Google Scholar</a> for citations.</p>

<div class="publications">
  <ol class="bibliography">
    {% for publication in site.data.publications.main %}
    {% assign paper_url = publication.arxiv | default: publication.page | default: publication.pdf %}
    <li>
      <article class="pub-row">
        {% if publication.image %}
        <a class="publication-media" href="{{ paper_url }}" aria-label="View {{ publication.title | escape }}">
          <img src="{{ publication.image | relative_url }}" class="teaser" alt="{{ publication.image_alt | default: publication.title | escape }}" loading="lazy" decoding="async">
        </a>
        {% endif %}
        <div class="publication-content">
          {% if publication.conference_short %}<span class="venue-badge">{{ publication.conference_short }}</span>{% endif %}
          <h3 class="title"><a href="{{ paper_url }}">{{ publication.title }}</a></h3>
          <div class="author">{{ publication.authors }}</div>
          <div class="periodical"><em>{{ publication.conference }}</em>{% if publication.notes %} <strong class="publication-note">{{ publication.notes }}</strong>{% endif %}</div>
          <div class="links">
            {% if publication.arxiv %}<a href="{{ publication.arxiv }}" class="btn">arXiv</a>{% endif %}
            {% if publication.pdf %}<a href="{{ publication.pdf }}" class="btn">PDF</a>{% endif %}
            {% if publication.code %}<a href="{{ publication.code }}" class="btn">Code</a>{% endif %}
            {% if publication.page %}<a href="{{ publication.page }}" class="btn">{{ publication.page_label | default: "Project Page" }}</a>{% endif %}
            {% if publication.bibtex %}<a href="{{ publication.bibtex }}" class="btn">BibTeX</a>{% endif %}
            {% if publication.others %}{{ publication.others }}{% endif %}
          </div>
        </div>
      </article>
    </li>
    {% endfor %}
  </ol>
</div>
