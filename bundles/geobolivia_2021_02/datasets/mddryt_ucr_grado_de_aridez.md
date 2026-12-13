---
type: "Dataset"
title: "Grado de aridez"
description: "Mapa de grado de aridez, Unidad de Contingencia Rural"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/mddryt.ucr_Grado_de_aridez"
    title: "Ítem archivado en Archive.org (mddryt.ucr_Grado_de_aridez)"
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
      es: "Grado de aridez"
    alt_label:
      - "mddryt:ucr_Grado_de_aridez"
      - "mddryt.ucr_Grado_de_aridez"
  distributions:
    - ref: "https://archive.org/download/mddryt.ucr_Grado_de_aridez/mddryt:ucr_Grado_de_aridez.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 970491
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Grado de aridez

Mapa de grado de aridez, Unidad de Contingencia Rural

## Ficha técnica

- **Capa original:** `mddryt:ucr_Grado_de_aridez`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`mddryt.ucr_Grado_de_aridez`](https://archive.org/details/mddryt.ucr_Grado_de_aridez)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (mddryt.ucr_Grado_de_aridez) (`https://archive.org/details/mddryt.ucr_Grado_de_aridez`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
