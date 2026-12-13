---
type: "Dataset"
title: "Salares del Estado Plurinacional de Bolivia, 2016"
description: "Localización y descripción de los salares del Estado Plurinacional"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_igm.SALARES"
    title: "Ítem archivado en Archive.org (geobolivia_igm.SALARES)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv"
    title: "Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv)"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2021-04-28T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Salares del Estado Plurinacional de Bolivia, 2016"
    alt_label:
      - "igm:SALARES"
      - "geobolivia_igm.SALARES"
  distributions:
    - ref: "https://archive.org/download/geobolivia_igm.SALARES/igm:SALARES.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 263046
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Salares del Estado Plurinacional de Bolivia, 2016

Localización y descripción de los salares del Estado Plurinacional

## Ficha técnica

- **Capa original:** `igm:SALARES`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_igm.SALARES`](https://archive.org/details/geobolivia_igm.SALARES)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_igm.SALARES) (`https://archive.org/details/geobolivia_igm.SALARES`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
