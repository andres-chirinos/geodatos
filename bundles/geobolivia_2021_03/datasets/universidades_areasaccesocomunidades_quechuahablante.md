---
type: "Dataset"
title: "Porcentaje de poblacion quechua hablante"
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
    resource: "https://archive.org/details/geobolivia_universidades.AreasAccesoComunidades_QuechuaHablante"
    title: "Ítem archivado en Archive.org (geobolivia_universidades.AreasAccesoComunidades_QuechuaHablante)"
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
      es: "Porcentaje de poblacion quechua hablante"
    alt_label:
      - "universidades:AreasAccesoComunidades_QuechuaHablante"
      - "geobolivia_universidades.AreasAccesoComunidades_QuechuaHablante"
  distributions:
    - ref: "https://archive.org/download/geobolivia_universidades.AreasAccesoComunidades_QuechuaHablante/universidades:AreasAccesoComunidades_QuechuaHablante.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 47397989
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Porcentaje de poblacion quechua hablante

Elaborado por la Universidad de Ginebra y la UMSA en base a los puntos de comunidades publicados por el INE, y modelos de accesiblidad segun Boillat 2012

## Ficha técnica

- **Capa original:** `universidades:AreasAccesoComunidades_QuechuaHablante`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_universidades.AreasAccesoComunidades_QuechuaHablante`](https://archive.org/details/geobolivia_universidades.AreasAccesoComunidades_QuechuaHablante)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_universidades.AreasAccesoComunidades_QuechuaHablante) (`https://archive.org/details/geobolivia_universidades.AreasAccesoComunidades_QuechuaHablante`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
