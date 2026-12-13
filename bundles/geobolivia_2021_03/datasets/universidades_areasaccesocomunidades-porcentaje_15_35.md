---
type: "Dataset"
title: "Porcentaje de poblacion entre 15 a 35 años"
description: "Elaborado por la Universidad de Ginebra y la UMSA en base a los puntos de comunidades publicados por el INE, y modelos de accesiblidad segun Boillat 2012"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_universidades.AreasAccesoComunidades-porcentaje_15_35"
    title: "Ítem archivado en Archive.org (geobolivia_universidades.AreasAccesoComunidades-porcentaje_15_35)"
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
      es: "Porcentaje de poblacion entre 15 a 35 años"
    alt_label:
      - "universidades:AreasAccesoComunidades-porcentaje_15_35"
      - "geobolivia_universidades.AreasAccesoComunidades-porcentaje_15_35"
  distributions:
    - ref: "https://archive.org/download/geobolivia_universidades.AreasAccesoComunidades-porcentaje_15_35/universidades:AreasAccesoComunidades-porcentaje_15_35.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 47411845
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Porcentaje de poblacion entre 15 a 35 años

Elaborado por la Universidad de Ginebra y la UMSA en base a los puntos de comunidades publicados por el INE, y modelos de accesiblidad segun Boillat 2012

## Ficha técnica

- **Capa original:** `universidades:AreasAccesoComunidades-porcentaje_15_35`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_universidades.AreasAccesoComunidades-porcentaje_15_35`](https://archive.org/details/geobolivia_universidades.AreasAccesoComunidades-porcentaje_15_35)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_universidades.AreasAccesoComunidades-porcentaje_15_35) (`https://archive.org/details/geobolivia_universidades.AreasAccesoComunidades-porcentaje_15_35`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
