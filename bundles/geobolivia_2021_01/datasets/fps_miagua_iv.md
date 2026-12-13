---
type: "Dataset"
title: "Localización de Proyectos Mi Agua IV Bolivia, 2017"
description: "Localización de proyectos de agua potable y riego del Programa MIAGUA IV ejecutados a través del FPS en sus programas de inversión, datos proporcionados por el Fondo Nacional de Inversión Productiva y Social (FPS)."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_fps.MIAGUA_IV"
    title: "Ítem archivado en Archive.org (geobolivia_fps.MIAGUA_IV)"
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
      es: "Localización de Proyectos Mi Agua IV Bolivia, 2017"
    alt_label:
      - "fps:MIAGUA_IV"
      - "geobolivia_fps.MIAGUA_IV"
  distributions:
    - ref: "https://archive.org/download/geobolivia_fps.MIAGUA_IV/fps:MIAGUA_IV.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 66301
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Localización de Proyectos Mi Agua IV Bolivia, 2017

Localización de proyectos de agua potable y riego del Programa MIAGUA IV ejecutados a través del FPS en sus programas de inversión, datos proporcionados por el Fondo Nacional de Inversión Productiva y Social (FPS).

## Ficha técnica

- **Capa original:** `fps:MIAGUA_IV`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_fps.MIAGUA_IV`](https://archive.org/details/geobolivia_fps.MIAGUA_IV)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_fps.MIAGUA_IV) (`https://archive.org/details/geobolivia_fps.MIAGUA_IV`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
