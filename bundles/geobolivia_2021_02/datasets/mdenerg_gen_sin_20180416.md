---
type: "Dataset"
title: "Centrales Generadoras al Sistema Interconectado Nacional, Bolivia 2018"
description: "Muestra las centrales generadoras que inyectan al Sistema Interconectado Nacional (SIN), como ser: Centrales Hidroeléctricas (HE), Termoeléctricas (TG), Biomasa (BM), Diesel Oil (DO), Eólica (EO), Solar fotovoltaica (SL), de acuerdo a reporte y codificación del Comité Nacional de Despacho de Carga…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/mdenerg.Gen_sin_20180416"
    title: "Ítem archivado en Archive.org (mdenerg.Gen_sin_20180416)"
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
      es: "Centrales Generadoras al Sistema Interconectado Nacional, Bolivia 2018"
    alt_label:
      - "mdenerg:Gen_sin_20180416"
      - "mdenerg.Gen_sin_20180416"
  distributions:
    - ref: "https://archive.org/download/mdenerg.Gen_sin_20180416/mdenerg:Gen_sin_20180416.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 15984
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Centrales Generadoras al Sistema Interconectado Nacional, Bolivia 2018

Muestra las centrales generadoras que inyectan al Sistema Interconectado Nacional (SIN), como ser: Centrales Hidroeléctricas (HE), Termoeléctricas (TG), Biomasa (BM), Diesel Oil (DO), Eólica (EO), Solar fotovoltaica (SL),  de acuerdo a reporte y codificación del Comité Nacional de Despacho de Carga CNDC.dato actualizado al 16 de abril 2018.

## Ficha técnica

- **Capa original:** `mdenerg:Gen_sin_20180416`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`mdenerg.Gen_sin_20180416`](https://archive.org/details/mdenerg.Gen_sin_20180416)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (mdenerg.Gen_sin_20180416) (`https://archive.org/details/mdenerg.Gen_sin_20180416`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
