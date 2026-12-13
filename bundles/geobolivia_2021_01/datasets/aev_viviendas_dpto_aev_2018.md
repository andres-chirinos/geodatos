---
type: "Dataset"
title: "Mapa de Viviendas Concluidas por Departamento Gestión 2018, Bolivia"
description: "Identifica un total de 23.031 viviendas concluidas por departamento en la gestión 2018, en el territorio nacional, lo que mejora la calidad de vida de la población boliviana. Dato de la Agencia Estatal de Viviendas a diciembre 2018."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_aev.Viviendas_Dpto_AEV_2018"
    title: "Ítem archivado en Archive.org (geobolivia_aev.Viviendas_Dpto_AEV_2018)"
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
      es: "Mapa de Viviendas Concluidas por Departamento Gestión 2018, Bolivia"
    alt_label:
      - "aev:Viviendas_Dpto_AEV_2018"
      - "geobolivia_aev.Viviendas_Dpto_AEV_2018"
  distributions:
    - ref: "https://archive.org/download/geobolivia_aev.Viviendas_Dpto_AEV_2018/aev:Viviendas_Dpto_AEV_2018.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8430035
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa de Viviendas Concluidas por Departamento Gestión 2018, Bolivia

Identifica un total de 23.031 viviendas concluidas por departamento en la gestión 2018, en el territorio nacional, lo que mejora la calidad de vida de la población boliviana.
Dato de la Agencia Estatal de Viviendas a diciembre 2018.

## Ficha técnica

- **Capa original:** `aev:Viviendas_Dpto_AEV_2018`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_aev.Viviendas_Dpto_AEV_2018`](https://archive.org/details/geobolivia_aev.Viviendas_Dpto_AEV_2018)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_aev.Viviendas_Dpto_AEV_2018) (`https://archive.org/details/geobolivia_aev.Viviendas_Dpto_AEV_2018`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
