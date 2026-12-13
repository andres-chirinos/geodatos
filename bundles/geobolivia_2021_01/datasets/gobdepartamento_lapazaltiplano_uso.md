---
type: "Dataset"
title: "La Paz, Altiplano - Uso actual del suelo"
description: "Zonificacion Agroecologica y Socioeconomica de la Cuenca del Altiplano del Departamento de La Paz"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/GobDepartamento.LaPazAltiplano_uso"
    title: "Ítem archivado en Archive.org (GobDepartamento.LaPazAltiplano_uso)"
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
      es: "La Paz, Altiplano - Uso actual del suelo"
    alt_label:
      - "GobDepartamento:LaPazAltiplano_uso"
      - "GobDepartamento.LaPazAltiplano_uso"
  distributions:
    - ref: "https://archive.org/download/GobDepartamento.LaPazAltiplano_uso/GobDepartamento:LaPazAltiplano_uso.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1109249
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# La Paz, Altiplano - Uso actual del suelo

Zonificacion Agroecologica y Socioeconomica de la Cuenca del Altiplano del Departamento de La Paz

## Ficha técnica

- **Capa original:** `GobDepartamento:LaPazAltiplano_uso`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`GobDepartamento.LaPazAltiplano_uso`](https://archive.org/details/GobDepartamento.LaPazAltiplano_uso)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (GobDepartamento.LaPazAltiplano_uso) (`https://archive.org/details/GobDepartamento.LaPazAltiplano_uso`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
