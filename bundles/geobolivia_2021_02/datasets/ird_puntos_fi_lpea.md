---
type: "Dataset"
title: "Puntos que indican el recorrido de los carros recolectores de desechos sólidos"
description: "Ubicación geográfica e información de los puntos que indican el inicio y el final de los recorridos que realizan los carros recolectores de basura."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_ird.Puntos_FI_LPEA"
    title: "Ítem archivado en Archive.org (geobolivia_ird.Puntos_FI_LPEA)"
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
      es: "Puntos que indican el recorrido de los carros recolectores de desechos sólidos"
    alt_label:
      - "ird:Puntos_FI_LPEA"
      - "geobolivia_ird.Puntos_FI_LPEA"
  distributions:
    - ref: "https://archive.org/download/geobolivia_ird.Puntos_FI_LPEA/ird:Puntos_FI_LPEA.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 80839
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Puntos que indican el recorrido de los carros recolectores de desechos sólidos

Ubicación geográfica e información de los puntos que indican el inicio y el final de los recorridos que realizan los carros recolectores de basura.

## Ficha técnica

- **Capa original:** `ird:Puntos_FI_LPEA`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_ird.Puntos_FI_LPEA`](https://archive.org/details/geobolivia_ird.Puntos_FI_LPEA)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_ird.Puntos_FI_LPEA) (`https://archive.org/details/geobolivia_ird.Puntos_FI_LPEA`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
