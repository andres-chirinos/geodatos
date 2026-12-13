---
type: "Dataset"
title: "Infraestructura Electrica del área metropolitana de La Paz"
description: "Líneas de infraestructura eléctrica del area metropolitana de La Paz."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/ird.infraestructura_electrica"
    title: "Ítem archivado en Archive.org (ird.infraestructura_electrica)"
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
      es: "Infraestructura Electrica del área metropolitana de La Paz"
    alt_label:
      - "ird:infraestructura_electrica"
      - "ird.infraestructura_electrica"
  distributions:
    - ref: "https://archive.org/download/ird.infraestructura_electrica/ird:infraestructura_electrica.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 25832
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Infraestructura Electrica del área metropolitana de La Paz

Líneas de infraestructura eléctrica del area metropolitana de La Paz.

## Ficha técnica

- **Capa original:** `ird:infraestructura_electrica`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`ird.infraestructura_electrica`](https://archive.org/details/ird.infraestructura_electrica)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (ird.infraestructura_electrica) (`https://archive.org/details/ird.infraestructura_electrica`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
