---
type: "Dataset"
title: "Redes de salud de las ciudades de La Paz y El Alto"
description: "Ubicación y area de cobertura de las redes de salud en las ciudades de La Paz y El Alto"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_ird.Redes"
    title: "Ítem archivado en Archive.org (geobolivia_ird.Redes)"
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
      es: "Redes de salud de las ciudades de La Paz y El Alto"
    alt_label:
      - "ird:Redes"
      - "geobolivia_ird.Redes"
  distributions:
    - ref: "https://archive.org/download/geobolivia_ird.Redes/ird:Redes.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 32152
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Redes de salud de las ciudades de La Paz y El Alto

Ubicación y area de cobertura de las redes de salud en las ciudades de La Paz y El Alto

## Ficha técnica

- **Capa original:** `ird:Redes`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_ird.Redes`](https://archive.org/details/geobolivia_ird.Redes)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_ird.Redes) (`https://archive.org/details/geobolivia_ird.Redes`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
