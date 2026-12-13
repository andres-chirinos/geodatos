---
type: "Dataset"
title: "Areas Protegidas Municipales 2012"
description: "Áreas protegidas a nivel municipal, declaradas bajo protección mediante Ordenanza Municipal. (actualizado a 2012)"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/sernap.ap_municipaleswgs84_2012"
    title: "Ítem archivado en Archive.org (sernap.ap_municipaleswgs84_2012)"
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
      es: "Areas Protegidas Municipales 2012"
    alt_label:
      - "sernap:ap_municipaleswgs84_2012"
      - "sernap.ap_municipaleswgs84_2012"
  distributions:
    - ref: "https://archive.org/download/sernap.ap_municipaleswgs84_2012/sernap:ap_municipaleswgs84_2012.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 530420
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Areas Protegidas Municipales 2012

Áreas protegidas a nivel municipal, declaradas bajo protección mediante Ordenanza Municipal. (actualizado a 2012)

## Ficha técnica

- **Capa original:** `sernap:ap_municipaleswgs84_2012`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`sernap.ap_municipaleswgs84_2012`](https://archive.org/details/sernap.ap_municipaleswgs84_2012)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (sernap.ap_municipaleswgs84_2012) (`https://archive.org/details/sernap.ap_municipaleswgs84_2012`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
