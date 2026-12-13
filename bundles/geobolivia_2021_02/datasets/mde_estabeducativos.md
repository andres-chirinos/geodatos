---
type: "Dataset"
title: "Establecimientos Educativos 2008"
description: "Capa vectorial mde:EstabEducativos de GeoBolivia — Archivo histórico 2021 archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/mde.EstabEducativos"
    title: "Ítem archivado en Archive.org (mde.EstabEducativos)"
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
      es: "Establecimientos Educativos 2008"
    alt_label:
      - "mde:EstabEducativos"
      - "mde.EstabEducativos"
  distributions:
    - ref: "https://archive.org/download/mde.EstabEducativos/mde:EstabEducativos.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9819218
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Establecimientos Educativos 2008

Capa vectorial mde:EstabEducativos de GeoBolivia — Archivo histórico 2021 archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mde:EstabEducativos`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`mde.EstabEducativos`](https://archive.org/details/mde.EstabEducativos)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (mde.EstabEducativos) (`https://archive.org/details/mde.EstabEducativos`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
