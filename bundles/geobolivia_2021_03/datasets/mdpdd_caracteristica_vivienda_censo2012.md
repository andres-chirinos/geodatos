---
type: "Dataset"
title: "Tenencia de la Vivienda según Municipio Censo 2012, Bolivia"
description: "Muestra la forma de tenencia de vivienda propia a nivel municipal en porcentaje, elaborado en base a los datos del Censo 2012 por GeoBolivia, con datos del Instituto Nacional de Estadística."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mdpdd.caracteristica_vivienda_censo2012"
    title: "Ítem archivado en Archive.org (geobolivia_mdpdd.caracteristica_vivienda_censo2012)"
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
      es: "Tenencia de la Vivienda según Municipio Censo 2012, Bolivia"
    alt_label:
      - "mdpdd:caracteristica_vivienda_censo2012"
      - "geobolivia_mdpdd.caracteristica_vivienda_censo2012"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mdpdd.caracteristica_vivienda_censo2012/mdpdd:caracteristica_vivienda_censo2012.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 17006110
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Tenencia de la Vivienda según Municipio Censo 2012, Bolivia

Muestra la forma de tenencia de vivienda propia a nivel municipal en porcentaje,  elaborado en base a los datos del Censo 2012 por GeoBolivia, con datos del Instituto Nacional de Estadística.

## Ficha técnica

- **Capa original:** `mdpdd:caracteristica_vivienda_censo2012`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mdpdd.caracteristica_vivienda_censo2012`](https://archive.org/details/geobolivia_mdpdd.caracteristica_vivienda_censo2012)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mdpdd.caracteristica_vivienda_censo2012) (`https://archive.org/details/geobolivia_mdpdd.caracteristica_vivienda_censo2012`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
