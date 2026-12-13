---
type: "Dataset"
title: "Red de Enlaces de Microondas (Nodos), Bolivia 2018"
description: "establece la Red de Enlaces de Microondas (Nodos) de los Operadores que brindan dicho servicio en el Estado Plurinacional de Bolivia."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_att.Nodos_Att"
    title: "Ítem archivado en Archive.org (geobolivia_att.Nodos_Att)"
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
      es: "Red de Enlaces de Microondas (Nodos), Bolivia 2018"
    alt_label:
      - "att:Nodos_Att"
      - "geobolivia_att.Nodos_Att"
  distributions:
    - ref: "https://archive.org/download/geobolivia_att.Nodos_Att/att:Nodos_Att.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 900802
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Red de Enlaces de Microondas (Nodos), Bolivia 2018

establece la Red de Enlaces de Microondas (Nodos) de los Operadores que brindan dicho servicio en el Estado Plurinacional de Bolivia.

## Ficha técnica

- **Capa original:** `att:Nodos_Att`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_att.Nodos_Att`](https://archive.org/details/geobolivia_att.Nodos_Att)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_att.Nodos_Att) (`https://archive.org/details/geobolivia_att.Nodos_Att`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
