---
type: "Dataset"
title: "Puntos Críticos de acumulación de basura en las ciudades de La Paz y El Alto"
description: "Ubicación geográfica e información de puntos de acumulación de basura en altas cantidades sin recoleccion"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_ird.Puntos_criticos_LPEA"
    title: "Ítem archivado en Archive.org (geobolivia_ird.Puntos_criticos_LPEA)"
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
      es: "Puntos Críticos de acumulación de basura en las ciudades de La Paz y El Alto"
    alt_label:
      - "ird:Puntos_criticos_LPEA"
      - "geobolivia_ird.Puntos_criticos_LPEA"
  distributions:
    - ref: "https://archive.org/download/geobolivia_ird.Puntos_criticos_LPEA/ird:Puntos_criticos_LPEA.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 59464
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Puntos Críticos de acumulación de basura en las ciudades de La Paz y El Alto

Ubicación geográfica e información de puntos de acumulación de basura en altas cantidades sin recoleccion

## Ficha técnica

- **Capa original:** `ird:Puntos_criticos_LPEA`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_ird.Puntos_criticos_LPEA`](https://archive.org/details/geobolivia_ird.Puntos_criticos_LPEA)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_ird.Puntos_criticos_LPEA) (`https://archive.org/details/geobolivia_ird.Puntos_criticos_LPEA`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
