---
# Leave the homepage title empty to use the site title
title: ''
date: 2022-10-24
type: landing

sections:
  - block: about.biography
    id: about
    content:
      title: Biography
      # Choose a user profile to display (a folder name within `content/authors/`)
      username: admin

  - block: news
    id: news
    content:
      title: News
      date_format: Jan 2006
      # Items live in data/cv/news.yaml
      data: news
    design:
      columns: '2'

  - block: experience
    id: experience
    content:
      title: Experience
      date_format: Jan 2006
      # Items live in data/cv/experience.yaml
      data: experience
    design:
      columns: '2'

  - block: collection
    id: selected
    content:
      title: Selected Publications
      text: Here are reported recent works that best represents his research.
      filters:
        folders:
          - publication
        featured_only: true
    design:
      columns: '2'
      view: citation

  - block: collection
    id: recentpub
    content:
      title: Recent Publications
      count: 6
      text: |-
        {{% callout note %}}
        Browse the complete record of {{< publication_count >}} publications, filterable by type and topic, on the [publications page](./publication/).
        {{% /callout %}}
      filters:
        folders:
          - publication
        exclude_featured: false
    design:
      columns: '2'
      view: citation

  - block: collection
    id: conferences
    content:
      title: Workshops & Chairing
      text: Workshops and sessions organised or chaired at international venues.
      filters:
        folders:
          - conferences
    design:
      columns: '2'
      view: compact

  - block: collection
    id: talks
    content:
      title: Invited Talks & Lectures
      filters:
        folders:
          - event
    design:
      columns: '2'
      view: compact

  - block: accomplishments
    id: awards
    content:
      title: Awards & Roles
      date_format: Jan 2006
      # Items live in data/cv/awards.yaml
      data: awards
    design:
      columns: '2'

  - block: markdown
    id: projects
    content:
      title: Research Projects
      text: |-
        **Work package lead**

        - **[STEM Skills for Humanities](https://stem4humanities.eu/)** — Erasmus+ (2023-1-IT02-KA220-HED-000164647). Lead of Work Package 2, "Upskilling of Humanities Professors": designing and delivering training that builds STEM competence among humanities faculty. *Sept 2024 – Oct 2025.*
        - **[AGRITECH.EU — Digital Agriculture for Sustainable Development](https://www.agridigital-skills.eu/)** — DIGITAL-2022-SKILLS-03 (Project N° 101123258). Lead of Work Packages 2 and 3, covering the shared training catalogue architecture and immersive AI- and XR-based modules for digital agriculture, and their integration into higher education curricula. *May 2025 – present.*

        **Participation**

        - **WHIM — Understanding WHat Is Mine** — PRIN 2022 (2022LYRT8E_002), on the sense of ownership over objects.
        - **CAPPELLAI** — AI supporting demand analysis and creativity in the hat-making sector. PR FESR Marche 2021–2027.
        - **PASTA** — Advanced and sustainable productivity for artisanal transformation 4.0. PR FESR Marche 2021–2027.
        - **MuseAI** — Enhancing museum interactions with AI. PR FESR Marche 2021–2027.
        - **IDEA** — Industrial defect identification in footwear production via deep learning object detection.
        - **G-NEXT** — Sustainable and digital product innovation. PR FESR Marche 2021–2027.
    design:
      columns: '1'
---
