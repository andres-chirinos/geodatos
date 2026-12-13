---
type: "Dataset"
title: "Presa - Cuenca Río Pilcomayo, Bolivia"
description: "Muestra la localización de 96 presas en la Cuenca del Río Pilcomayo ubicado en los departamentos: Oruro, Potosí, Chuquisaca y Tarija, los usos son: Agua Potable, Minería y Riego. Dato obtenido del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2016, a escala 1:250.000"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mdmaya.CPilcomayo_Presas"
    title: "Ítem archivado en Archive.org (geobolivia_mdmaya.CPilcomayo_Presas)"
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
      es: "Presa - Cuenca Río Pilcomayo, Bolivia"
    alt_label:
      - "mdmaya:CPilcomayo_Presas"
      - "geobolivia_mdmaya.CPilcomayo_Presas"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mdmaya.CPilcomayo_Presas/mdmaya:CPilcomayo_Presas.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 49784
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Presa - Cuenca Río Pilcomayo, Bolivia

Muestra la localización de 96 presas en la Cuenca del Río Pilcomayo ubicado en los departamentos: Oruro, Potosí, Chuquisaca y Tarija, los usos son: Agua Potable, Minería y Riego. Dato obtenido del Viceministerio de Recursos Hídricos y Riego, ha noviembre del 2016, a escala 1:250.000

## Ficha técnica

- **Capa original:** `mdmaya:CPilcomayo_Presas`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mdmaya.CPilcomayo_Presas`](https://archive.org/details/geobolivia_mdmaya.CPilcomayo_Presas)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mdmaya.CPilcomayo_Presas) (`https://archive.org/details/geobolivia_mdmaya.CPilcomayo_Presas`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
