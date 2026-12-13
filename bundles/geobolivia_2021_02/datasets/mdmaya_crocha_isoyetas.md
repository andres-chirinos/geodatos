---
type: "Dataset"
title: "Isoyetas - Cuenca Río Rocha, Bolivia"
description: "Muestra las isoyetas que se hallan en la Cuenca del Río Rocha del departamento de Cochabamba, que van de 350 a 1250 milímetros. La isoyeta o isohieta es una isolínea que une los puntos en un plano cartográfico que presentan la misma precipitación en la unidad de tiempo considerada, información del…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/mdmaya.CRocha_Isoyetas"
    title: "Ítem archivado en Archive.org (mdmaya.CRocha_Isoyetas)"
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
      es: "Isoyetas - Cuenca Río Rocha, Bolivia"
    alt_label:
      - "mdmaya:CRocha_Isoyetas"
      - "mdmaya.CRocha_Isoyetas"
  distributions:
    - ref: "https://archive.org/download/mdmaya.CRocha_Isoyetas/mdmaya:CRocha_Isoyetas.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 93576
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Isoyetas - Cuenca Río Rocha, Bolivia

Muestra las isoyetas que se hallan en la Cuenca del Río Rocha del departamento de Cochabamba, que van de 350 a 1250 milímetros. La isoyeta o isohieta es una isolínea que une los puntos en un plano cartográfico que presentan la misma precipitación en la unidad de tiempo considerada, información del Viceministerio de Recursos Hídricos y Riego, ha marzo del 2017.

## Ficha técnica

- **Capa original:** `mdmaya:CRocha_Isoyetas`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`mdmaya.CRocha_Isoyetas`](https://archive.org/details/mdmaya.CRocha_Isoyetas)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (mdmaya.CRocha_Isoyetas) (`https://archive.org/details/mdmaya.CRocha_Isoyetas`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
