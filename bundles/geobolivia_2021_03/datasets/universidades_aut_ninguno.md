---
type: "Dataset"
title: "Mapa de comunidades sin autoidentificación indigena-originaria, 2001"
description: "Población mayor de 15 años según autoidentificacion con pueblos originarios e indígenas (datos del Censo Nacional de Población y Vivienda 2001), elaborado por la Universidad de Ginebra y la UMSA"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_universidades.aut_ninguno"
    title: "Ítem archivado en Archive.org (geobolivia_universidades.aut_ninguno)"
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
      es: "Mapa de comunidades sin autoidentificación indigena-originaria, 2001"
    alt_label:
      - "universidades:aut_ninguno"
      - "geobolivia_universidades.aut_ninguno"
  distributions:
    - ref: "https://archive.org/download/geobolivia_universidades.aut_ninguno/universidades:aut_ninguno.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 28727184
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa de comunidades sin autoidentificación indigena-originaria, 2001

Población mayor de 15 años según autoidentificacion con pueblos originarios e indígenas (datos del Censo Nacional de Población y Vivienda 2001), elaborado por la Universidad de Ginebra y la UMSA

## Ficha técnica

- **Capa original:** `universidades:aut_ninguno`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_universidades.aut_ninguno`](https://archive.org/details/geobolivia_universidades.aut_ninguno)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_universidades.aut_ninguno) (`https://archive.org/details/geobolivia_universidades.aut_ninguno`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
