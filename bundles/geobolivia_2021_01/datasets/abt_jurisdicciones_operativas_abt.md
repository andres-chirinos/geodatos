---
type: "Dataset"
title: "JURISDICCIONES_OPERATIVAS_ABT"
description: "Muestra las jurisdicciones operativas de la Autoridad de Fiscalización y Control Social de Bosques y Tierra (ABT), que se encuentran en el territorio nacional, información proporcionada de la ABT."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/abt.JURISDICCIONES_OPERATIVAS_ABT"
    title: "Ítem archivado en Archive.org (abt.JURISDICCIONES_OPERATIVAS_ABT)"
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
      es: "JURISDICCIONES_OPERATIVAS_ABT"
    alt_label:
      - "abt:JURISDICCIONES_OPERATIVAS_ABT"
      - "abt.JURISDICCIONES_OPERATIVAS_ABT"
  distributions:
    - ref: "https://archive.org/download/abt.JURISDICCIONES_OPERATIVAS_ABT/abt:JURISDICCIONES_OPERATIVAS_ABT.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7113019
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# JURISDICCIONES_OPERATIVAS_ABT

Muestra las jurisdicciones operativas de la Autoridad de Fiscalización y Control Social de Bosques y Tierra (ABT), que se encuentran en el territorio nacional, información proporcionada de la ABT.

## Ficha técnica

- **Capa original:** `abt:JURISDICCIONES_OPERATIVAS_ABT`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`abt.JURISDICCIONES_OPERATIVAS_ABT`](https://archive.org/details/abt.JURISDICCIONES_OPERATIVAS_ABT)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (abt.JURISDICCIONES_OPERATIVAS_ABT) (`https://archive.org/details/abt.JURISDICCIONES_OPERATIVAS_ABT`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
