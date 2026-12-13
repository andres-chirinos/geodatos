---
type: "Dataset"
title: "Oficinas de Fundempresa a Nivel Nacional Bolivia, 2017"
description: "Muestra todas las oficinas geo localizadas en el territorio nacional. Fundempresa es una fundación sin fines de lucro que apoya al desarrollo empresarial y opera el Registro de Comercio de Bolivia, brindando un servicio eficiente a los empresarios y al Estado, orientada a la mejora continua. Dato a…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mddpyep.FUNDEMPRESA2017"
    title: "Ítem archivado en Archive.org (geobolivia_mddpyep.FUNDEMPRESA2017)"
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
      es: "Oficinas de Fundempresa a Nivel Nacional Bolivia, 2017"
    alt_label:
      - "mddpyep:FUNDEMPRESA2017"
      - "geobolivia_mddpyep.FUNDEMPRESA2017"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mddpyep.FUNDEMPRESA2017/mddpyep:FUNDEMPRESA2017.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7275
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Oficinas de Fundempresa a Nivel Nacional Bolivia, 2017

Muestra todas las oficinas geo localizadas en el territorio nacional. Fundempresa es una fundación sin fines de lucro que apoya al desarrollo empresarial y opera el Registro de Comercio de Bolivia, brindando un servicio eficiente a los empresarios y al Estado, orientada a la mejora continua. Dato actualizado hasta julio del 2017.

## Ficha técnica

- **Capa original:** `mddpyep:FUNDEMPRESA2017`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mddpyep.FUNDEMPRESA2017`](https://archive.org/details/geobolivia_mddpyep.FUNDEMPRESA2017)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mddpyep.FUNDEMPRESA2017) (`https://archive.org/details/geobolivia_mddpyep.FUNDEMPRESA2017`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
