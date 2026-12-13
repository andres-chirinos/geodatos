---
type: "Dataset"
title: "Proyectos Riego, Bolivia 2018"
description: "Muestra la distribución de proyectos de riego, actualizado hasta marzo del 2018, elaborados por el VRHR, escala 1:250.000"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mdmaya.Proyecto_Riego_Inversion_05032018"
    title: "Ítem archivado en Archive.org (geobolivia_mdmaya.Proyecto_Riego_Inversion_05032018)"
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
      es: "Proyectos Riego, Bolivia 2018"
    alt_label:
      - "mdmaya:Proyecto_Riego_Inversion_05032018"
      - "geobolivia_mdmaya.Proyecto_Riego_Inversion_05032018"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mdmaya.Proyecto_Riego_Inversion_05032018/mdmaya:Proyecto_Riego_Inversion_05032018.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 708661
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Proyectos Riego, Bolivia 2018

Muestra la distribución de proyectos de riego, actualizado hasta marzo del 2018, elaborados por el VRHR, escala 1:250.000

## Ficha técnica

- **Capa original:** `mdmaya:Proyecto_Riego_Inversion_05032018`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mdmaya.Proyecto_Riego_Inversion_05032018`](https://archive.org/details/geobolivia_mdmaya.Proyecto_Riego_Inversion_05032018)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mdmaya.Proyecto_Riego_Inversion_05032018) (`https://archive.org/details/geobolivia_mdmaya.Proyecto_Riego_Inversion_05032018`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
