---
type: "Dataset"
title: "Eventos naturales por distritos"
description: "Eventos naturales por distritos de la Ciudad de La Paz y El Alto"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/ird.Eventos_por_distritos"
    title: "Ítem archivado en Archive.org (ird.Eventos_por_distritos)"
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
      es: "Eventos naturales por distritos"
    alt_label:
      - "ird:Eventos_por_distritos"
      - "ird.Eventos_por_distritos"
  distributions:
    - ref: "https://archive.org/download/ird.Eventos_por_distritos/ird:Eventos_por_distritos.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 49292
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Eventos naturales por distritos

Eventos naturales por distritos de la Ciudad de La Paz y El Alto

## Ficha técnica

- **Capa original:** `ird:Eventos_por_distritos`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`ird.Eventos_por_distritos`](https://archive.org/details/ird.Eventos_por_distritos)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (ird.Eventos_por_distritos) (`https://archive.org/details/ird.Eventos_por_distritos`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
