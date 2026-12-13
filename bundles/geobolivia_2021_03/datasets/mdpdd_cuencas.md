---
type: "Dataset"
title: "Cuencas Principales"
description: "Direccion Nacional de Cuencas Hidrograficas - Plan Nacional de Manejo de Cuencas Hidrograficas en Bolivia (PLAMACH-BOL)"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/mdpdd.cuencas"
    title: "Ítem archivado en Archive.org (mdpdd.cuencas)"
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
      es: "Cuencas Principales"
    alt_label:
      - "mdpdd:cuencas"
      - "mdpdd.cuencas"
  distributions:
    - ref: "https://archive.org/download/mdpdd.cuencas/mdpdd:cuencas.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 444409
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Cuencas Principales

Direccion Nacional de Cuencas Hidrograficas - Plan Nacional de Manejo de Cuencas Hidrograficas en Bolivia (PLAMACH-BOL)

## Ficha técnica

- **Capa original:** `mdpdd:cuencas`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`mdpdd.cuencas`](https://archive.org/details/mdpdd.cuencas)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (mdpdd.cuencas) (`https://archive.org/details/mdpdd.cuencas`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
