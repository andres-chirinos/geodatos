---
type: "Dataset"
title: "Cuenca Lago Poopó - Cuencas Nivel 5, Bolivia"
description: "Muestra las cuencas hidrográficas nivel 5 en la cuenca del Lago Poopó, que es parte del Plan Director. Dato del Viceministerio de Recursos Hídricos y Riego a marzo 2018."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/mdmaya.CPoopo_microcuencas"
    title: "Ítem archivado en Archive.org (mdmaya.CPoopo_microcuencas)"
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
      es: "Cuenca Lago Poopó - Cuencas Nivel 5, Bolivia"
    alt_label:
      - "mdmaya:CPoopo_microcuencas"
      - "mdmaya.CPoopo_microcuencas"
  distributions:
    - ref: "https://archive.org/download/mdmaya.CPoopo_microcuencas/mdmaya:CPoopo_microcuencas.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1063786
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Cuenca Lago Poopó - Cuencas Nivel 5, Bolivia

Muestra las cuencas hidrográficas nivel 5 en la cuenca del Lago Poopó, que es parte del Plan Director. Dato del Viceministerio de Recursos Hídricos y Riego a marzo 2018.

## Ficha técnica

- **Capa original:** `mdmaya:CPoopo_microcuencas`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`mdmaya.CPoopo_microcuencas`](https://archive.org/details/mdmaya.CPoopo_microcuencas)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (mdmaya.CPoopo_microcuencas) (`https://archive.org/details/mdmaya.CPoopo_microcuencas`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
