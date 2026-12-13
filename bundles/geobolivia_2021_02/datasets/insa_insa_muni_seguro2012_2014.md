---
type: "Dataset"
title: "Municipios con seguro agrario 2012-2014"
description: "Identificación de municipios con seguro agrario 2012-2013 según INSA"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_insa.insa_muni_seguro2012_2014"
    title: "Ítem archivado en Archive.org (geobolivia_insa.insa_muni_seguro2012_2014)"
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
      es: "Municipios con seguro agrario 2012-2014"
    alt_label:
      - "insa:insa_muni_seguro2012_2014"
      - "geobolivia_insa.insa_muni_seguro2012_2014"
  distributions:
    - ref: "https://archive.org/download/geobolivia_insa.insa_muni_seguro2012_2014/insa:insa_muni_seguro2012_2014.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 25264408
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Municipios con seguro agrario 2012-2014

Identificación de municipios con seguro agrario 2012-2013 según INSA

## Ficha técnica

- **Capa original:** `insa:insa_muni_seguro2012_2014`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_insa.insa_muni_seguro2012_2014`](https://archive.org/details/geobolivia_insa.insa_muni_seguro2012_2014)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_insa.insa_muni_seguro2012_2014) (`https://archive.org/details/geobolivia_insa.insa_muni_seguro2012_2014`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
