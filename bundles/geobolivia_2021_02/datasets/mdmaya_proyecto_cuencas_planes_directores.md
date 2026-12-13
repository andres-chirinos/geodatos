---
type: "Dataset"
title: "Proyectos Planes Directores de Cuencas, Bolivia 2018"
description: "Muestra las 7 cuencas de Planes Directores a nivel Bolivia, a escala 1:100.000"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mdmaya.Proyecto_Cuencas_Planes_Directores"
    title: "Ítem archivado en Archive.org (geobolivia_mdmaya.Proyecto_Cuencas_Planes_Directores)"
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
      es: "Proyectos Planes Directores de Cuencas, Bolivia 2018"
    alt_label:
      - "mdmaya:Proyecto_Cuencas_Planes_Directores"
      - "geobolivia_mdmaya.Proyecto_Cuencas_Planes_Directores"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mdmaya.Proyecto_Cuencas_Planes_Directores/mdmaya:Proyecto_Cuencas_Planes_Directores.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5736562
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Proyectos Planes Directores de Cuencas, Bolivia 2018

Muestra las 7 cuencas de Planes Directores a nivel Bolivia, a escala 1:100.000

## Ficha técnica

- **Capa original:** `mdmaya:Proyecto_Cuencas_Planes_Directores`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mdmaya.Proyecto_Cuencas_Planes_Directores`](https://archive.org/details/geobolivia_mdmaya.Proyecto_Cuencas_Planes_Directores)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mdmaya.Proyecto_Cuencas_Planes_Directores) (`https://archive.org/details/geobolivia_mdmaya.Proyecto_Cuencas_Planes_Directores`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
