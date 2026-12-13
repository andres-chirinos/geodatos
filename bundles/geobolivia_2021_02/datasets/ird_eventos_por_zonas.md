---
type: "Dataset"
title: "Eventos naturales por zona"
description: "Eventos naturales por zona de las ciudades de La Paz y El Alto"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/ird.Eventos_por_zonas"
    title: "Ítem archivado en Archive.org (ird.Eventos_por_zonas)"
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
      es: "Eventos naturales por zona"
    alt_label:
      - "ird:Eventos_por_zonas"
      - "ird.Eventos_por_zonas"
  distributions:
    - ref: "https://archive.org/download/ird.Eventos_por_zonas/ird:Eventos_por_zonas.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 251236
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Eventos naturales por zona

Eventos naturales por zona de las ciudades de La Paz y El Alto

## Ficha técnica

- **Capa original:** `ird:Eventos_por_zonas`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`ird.Eventos_por_zonas`](https://archive.org/details/ird.Eventos_por_zonas)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (ird.Eventos_por_zonas) (`https://archive.org/details/ird.Eventos_por_zonas`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
