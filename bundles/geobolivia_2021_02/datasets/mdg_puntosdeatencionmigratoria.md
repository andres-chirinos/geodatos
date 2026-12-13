---
type: "Dataset"
title: "Puntos de Atencion Migratoria"
description: "Publicado por la Direccion General de Migracion"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mdg.PuntosDeAtencionMigratoria"
    title: "Ítem archivado en Archive.org (geobolivia_mdg.PuntosDeAtencionMigratoria)"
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
      es: "Puntos de Atencion Migratoria"
    alt_label:
      - "mdg:PuntosDeAtencionMigratoria"
      - "geobolivia_mdg.PuntosDeAtencionMigratoria"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mdg.PuntosDeAtencionMigratoria/mdg:PuntosDeAtencionMigratoria.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9748
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Puntos de Atencion Migratoria

Publicado por la Direccion General de Migracion

## Ficha técnica

- **Capa original:** `mdg:PuntosDeAtencionMigratoria`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mdg.PuntosDeAtencionMigratoria`](https://archive.org/details/geobolivia_mdg.PuntosDeAtencionMigratoria)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mdg.PuntosDeAtencionMigratoria) (`https://archive.org/details/geobolivia_mdg.PuntosDeAtencionMigratoria`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
