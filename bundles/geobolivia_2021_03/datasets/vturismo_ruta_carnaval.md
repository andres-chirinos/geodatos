---
type: "Dataset"
title: "Ruta del Carnaval de Oruro 2013"
description: "Ruta de la entrada folklórica del Carnaval de Oruro 2013."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_vturismo.ruta_carnaval"
    title: "Ítem archivado en Archive.org (geobolivia_vturismo.ruta_carnaval)"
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
      es: "Ruta del Carnaval de Oruro 2013"
    alt_label:
      - "vturismo:ruta_carnaval"
      - "geobolivia_vturismo.ruta_carnaval"
  distributions:
    - ref: "https://archive.org/download/geobolivia_vturismo.ruta_carnaval/vturismo:ruta_carnaval.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 657
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Ruta del Carnaval de Oruro 2013

Ruta de la entrada folklórica del Carnaval de Oruro 2013.

## Ficha técnica

- **Capa original:** `vturismo:ruta_carnaval`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_vturismo.ruta_carnaval`](https://archive.org/details/geobolivia_vturismo.ruta_carnaval)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_vturismo.ruta_carnaval) (`https://archive.org/details/geobolivia_vturismo.ruta_carnaval`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
