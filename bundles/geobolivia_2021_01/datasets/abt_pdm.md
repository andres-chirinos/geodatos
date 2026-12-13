---
type: "Dataset"
title: "Planes de Desmonte 2012"
description: "Supervisados por la Autoridad de Fiscalización y Control Social de Bosques y Tierra (ABT), actualizado hasta junio de 2012."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_abt.PDM"
    title: "Ítem archivado en Archive.org (geobolivia_abt.PDM)"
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
      es: "Planes de Desmonte 2012"
    alt_label:
      - "abt:PDM"
      - "geobolivia_abt.PDM"
  distributions:
    - ref: "https://archive.org/download/geobolivia_abt.PDM/abt:PDM.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6491111
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Planes de Desmonte 2012

Supervisados por la Autoridad de Fiscalización y Control Social de Bosques y Tierra (ABT), actualizado hasta junio de 2012.

## Ficha técnica

- **Capa original:** `abt:PDM`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_abt.PDM`](https://archive.org/details/geobolivia_abt.PDM)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_abt.PDM) (`https://archive.org/details/geobolivia_abt.PDM`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
