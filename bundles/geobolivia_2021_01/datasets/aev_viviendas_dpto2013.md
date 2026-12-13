---
type: "Dataset"
title: "Viviendas Concluidas por Departamento Gestión 2013, Bolivia"
description: "Identifica un total de 1.394 viviendas concluidas por departamento en la gestión 2013, en el territorio nacional, este proyecto mejora la calidad de vida de la población boliviana. Dato obtenido de la página web de la Agencia Estatal de Viviendas en fecha 30 de noviembre del 2017."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_aev.viviendas_dpto2013"
    title: "Ítem archivado en Archive.org (geobolivia_aev.viviendas_dpto2013)"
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
      es: "Viviendas Concluidas por Departamento Gestión 2013, Bolivia"
    alt_label:
      - "aev:viviendas_dpto2013"
      - "geobolivia_aev.viviendas_dpto2013"
  distributions:
    - ref: "https://archive.org/download/geobolivia_aev.viviendas_dpto2013/aev:viviendas_dpto2013.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7775857
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Viviendas Concluidas por Departamento Gestión 2013, Bolivia

Identifica un total de 1.394 viviendas concluidas por departamento en la gestión 2013, en el territorio nacional, este proyecto mejora la calidad de vida de la población boliviana. Dato obtenido de la página web de la Agencia Estatal de Viviendas en fecha 30 de noviembre del 2017.

## Ficha técnica

- **Capa original:** `aev:viviendas_dpto2013`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_aev.viviendas_dpto2013`](https://archive.org/details/geobolivia_aev.viviendas_dpto2013)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_aev.viviendas_dpto2013) (`https://archive.org/details/geobolivia_aev.viviendas_dpto2013`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
