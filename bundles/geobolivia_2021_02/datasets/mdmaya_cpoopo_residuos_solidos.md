---
type: "Dataset"
title: "Cuenca Lago Poopó - Residuos Sólidos, Bolivia"
description: "Localización de los programas de Residuos Sólidos de la Cuenca Lago Poopó, corresponde a tres municipios: Huanuni, Antequera y Pazña. Dato del Viceministerio de Recursos Hídricos y Riego a noviembre 2016."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/mdmaya.CPoopo_residuos_solidos"
    title: "Ítem archivado en Archive.org (mdmaya.CPoopo_residuos_solidos)"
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
      es: "Cuenca Lago Poopó - Residuos Sólidos, Bolivia"
    alt_label:
      - "mdmaya:CPoopo_residuos_solidos"
      - "mdmaya.CPoopo_residuos_solidos"
  distributions:
    - ref: "https://archive.org/download/mdmaya.CPoopo_residuos_solidos/mdmaya:CPoopo_residuos_solidos.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1550
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Cuenca Lago Poopó - Residuos Sólidos, Bolivia

Localización de los programas de Residuos Sólidos de la Cuenca Lago Poopó, corresponde a tres municipios: Huanuni, Antequera y Pazña. Dato del Viceministerio de Recursos Hídricos y Riego a noviembre 2016.

## Ficha técnica

- **Capa original:** `mdmaya:CPoopo_residuos_solidos`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`mdmaya.CPoopo_residuos_solidos`](https://archive.org/details/mdmaya.CPoopo_residuos_solidos)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (mdmaya.CPoopo_residuos_solidos) (`https://archive.org/details/mdmaya.CPoopo_residuos_solidos`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
