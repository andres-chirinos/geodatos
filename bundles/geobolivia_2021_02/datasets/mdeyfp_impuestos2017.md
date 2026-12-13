---
type: "Dataset"
title: "Oficinas de Impuestos Nacionales Bolivia, 2017"
description: "Muestra todas las oficinas geo localizadas en el territorio nacional, con direcciones donde el púbico puede realizar las consultas y los trámites respectivos. La misión institucional es recaudar los recursos provenientes de los impuestos nacionales que el Estado Plurinacional requiere para consolid…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mdeyfp.IMPUESTOS2017"
    title: "Ítem archivado en Archive.org (geobolivia_mdeyfp.IMPUESTOS2017)"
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
      es: "Oficinas de Impuestos Nacionales Bolivia, 2017"
    alt_label:
      - "mdeyfp:IMPUESTOS2017"
      - "geobolivia_mdeyfp.IMPUESTOS2017"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mdeyfp.IMPUESTOS2017/mdeyfp:IMPUESTOS2017.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 15900
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Oficinas de Impuestos Nacionales Bolivia, 2017

Muestra todas las oficinas geo localizadas en el territorio nacional, con direcciones donde el púbico puede realizar las consultas y los trámites respectivos. La misión institucional es recaudar los recursos provenientes de los impuestos nacionales que el Estado Plurinacional requiere para consolidar el Modelo Económico Social Comunitario Productivo para el Vivir Bien. Información elaborada hasta julio del 2017.

## Ficha técnica

- **Capa original:** `mdeyfp:IMPUESTOS2017`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mdeyfp.IMPUESTOS2017`](https://archive.org/details/geobolivia_mdeyfp.IMPUESTOS2017)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mdeyfp.IMPUESTOS2017) (`https://archive.org/details/geobolivia_mdeyfp.IMPUESTOS2017`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
