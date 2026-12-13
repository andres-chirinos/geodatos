---
type: "Dataset"
title: "Santa Cruz - Colecta de Mamiferos"
description: "Publicado por el Gobierno Departamental de Santa Cruz"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_GobDepartamento.ColectaMamiferos"
    title: "Ítem archivado en Archive.org (geobolivia_GobDepartamento.ColectaMamiferos)"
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
      es: "Santa Cruz - Colecta de Mamiferos"
    alt_label:
      - "GobDepartamento:ColectaMamiferos"
      - "geobolivia_GobDepartamento.ColectaMamiferos"
  distributions:
    - ref: "https://archive.org/download/geobolivia_GobDepartamento.ColectaMamiferos/GobDepartamento:ColectaMamiferos.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1853080
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Santa Cruz - Colecta de Mamiferos

Publicado por el Gobierno Departamental de Santa Cruz

## Ficha técnica

- **Capa original:** `GobDepartamento:ColectaMamiferos`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_GobDepartamento.ColectaMamiferos`](https://archive.org/details/geobolivia_GobDepartamento.ColectaMamiferos)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_GobDepartamento.ColectaMamiferos) (`https://archive.org/details/geobolivia_GobDepartamento.ColectaMamiferos`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
