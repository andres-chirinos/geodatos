---
type: "Dataset"
title: "Areas Resevadas en La Paz"
description: "Mapa de Areas reservadas en el departamento de La Paz"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/mdhye.AreasResevadasLaPaz"
    title: "Ítem archivado en Archive.org (mdhye.AreasResevadasLaPaz)"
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
      es: "Areas Resevadas en La Paz"
    alt_label:
      - "mdhye:AreasResevadasLaPaz"
      - "mdhye.AreasResevadasLaPaz"
  distributions:
    - ref: "https://archive.org/download/mdhye.AreasResevadasLaPaz/mdhye:AreasResevadasLaPaz.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3899
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Areas Resevadas en La Paz

Mapa de Areas reservadas en el departamento de La Paz

## Ficha técnica

- **Capa original:** `mdhye:AreasResevadasLaPaz`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`mdhye.AreasResevadasLaPaz`](https://archive.org/details/mdhye.AreasResevadasLaPaz)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (mdhye.AreasResevadasLaPaz) (`https://archive.org/details/mdhye.AreasResevadasLaPaz`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
