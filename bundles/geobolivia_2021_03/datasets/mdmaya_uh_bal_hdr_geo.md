---
type: "Dataset"
title: "Mapa de Balance Hidrico Promedio Anual Bolivia, 2016"
description: "Este mapa muestra los valores de Precipitación, Evapotranspiración real y Escorrentía media anual por Unidad Hidrográfica, los valores obtenidos para cada una de las Unidades Hidrográficas de las tres grandes regiones hidrográficas están agrupados por niveles de clasificación según la metodología P…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mdmaya.UH_BAL_HDR_GEO"
    title: "Ítem archivado en Archive.org (geobolivia_mdmaya.UH_BAL_HDR_GEO)"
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
      es: "Mapa de Balance Hidrico Promedio Anual Bolivia, 2016"
    alt_label:
      - "mdmaya:UH_BAL_HDR_GEO"
      - "geobolivia_mdmaya.UH_BAL_HDR_GEO"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mdmaya.UH_BAL_HDR_GEO/mdmaya:UH_BAL_HDR_GEO.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 49610190
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa de Balance Hidrico Promedio Anual Bolivia, 2016

Este mapa muestra los valores de Precipitación, Evapotranspiración real y Escorrentía media anual por Unidad Hidrográfica, los valores obtenidos para cada una de las Unidades Hidrográficas de las tres grandes regiones hidrográficas están agrupados por niveles de clasificación según la metodología Pfafstetter. Comprende los periodos 1998/99 y 2010/11.

## Ficha técnica

- **Capa original:** `mdmaya:UH_BAL_HDR_GEO`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mdmaya.UH_BAL_HDR_GEO`](https://archive.org/details/geobolivia_mdmaya.UH_BAL_HDR_GEO)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mdmaya.UH_BAL_HDR_GEO) (`https://archive.org/details/geobolivia_mdmaya.UH_BAL_HDR_GEO`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
