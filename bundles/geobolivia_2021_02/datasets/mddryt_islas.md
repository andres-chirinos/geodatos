---
type: "Dataset"
title: "Islas"
description: "Publicado por el Sistema Unico Nacional de Información de la Tierra (SUNIT)"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/mddryt.Islas"
    title: "Ítem archivado en Archive.org (mddryt.Islas)"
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
      es: "Islas"
    alt_label:
      - "mddryt:Islas"
      - "mddryt.Islas"
  distributions:
    - ref: "https://archive.org/download/mddryt.Islas/mddryt:Islas.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 647063
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Islas

Publicado por el Sistema Unico Nacional de Información de la Tierra (SUNIT)

## Ficha técnica

- **Capa original:** `mddryt:Islas`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`mddryt.Islas`](https://archive.org/details/mddryt.Islas)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (mddryt.Islas) (`https://archive.org/details/mddryt.Islas`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
