---
type: "Dataset"
title: "Bancos de sangre y servicios de transfusión, 2016"
description: "Este mapa muestra la ubicación de los bancos de sangres y servicios de transfusión sanguínea a nivel nacional, se describe el nombre del recinto, la tipología y el sistema al que pertenece. Elaborado por el Ministerio Salud, con datos actualizados a febrero de 2016."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/msyd.banco_sangre_tranfusion_102015"
    title: "Ítem archivado en Archive.org (msyd.banco_sangre_tranfusion_102015)"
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
      es: "Bancos de sangre y servicios de transfusión, 2016"
    alt_label:
      - "msyd:banco_sangre_tranfusion_102015"
      - "msyd.banco_sangre_tranfusion_102015"
  distributions:
    - ref: "https://archive.org/download/msyd.banco_sangre_tranfusion_102015/msyd:banco_sangre_tranfusion_102015.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 32269
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Bancos de sangre y servicios de transfusión, 2016

Este mapa muestra la ubicación de los bancos de sangres y servicios de transfusión sanguínea a nivel nacional, se describe el nombre del recinto, la tipología y el sistema al que pertenece. Elaborado por el Ministerio Salud, con datos actualizados a febrero de 2016.

## Ficha técnica

- **Capa original:** `msyd:banco_sangre_tranfusion_102015`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`msyd.banco_sangre_tranfusion_102015`](https://archive.org/details/msyd.banco_sangre_tranfusion_102015)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (msyd.banco_sangre_tranfusion_102015) (`https://archive.org/details/msyd.banco_sangre_tranfusion_102015`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
