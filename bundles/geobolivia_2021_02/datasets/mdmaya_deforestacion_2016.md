---
type: "Dataset"
title: "Localización de Áreas Deforestadas gestión 2016, Bolivia 2017"
description: "Localiza las áreas deforestadas durante la gestión 2016 en el territorio nacional, se utilizaron imágenes de satélite Landsat 8 y realizando procesos de clasificación de vegetación, se ha obtenido la cobertura de deforestación. Elaborado por Sala de Observación Bolivia - SoB - OTCA, en coordinación…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mdmaya.deforestacion_2016"
    title: "Ítem archivado en Archive.org (geobolivia_mdmaya.deforestacion_2016)"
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
      es: "Localización de Áreas Deforestadas gestión 2016, Bolivia 2017"
    alt_label:
      - "mdmaya:deforestacion_2016"
      - "geobolivia_mdmaya.deforestacion_2016"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mdmaya.deforestacion_2016/mdmaya:deforestacion_2016.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 39919325
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Localización de Áreas Deforestadas gestión 2016, Bolivia 2017

Localiza las áreas deforestadas durante la gestión 2016 en el territorio nacional, se utilizaron imágenes de satélite Landsat 8 y realizando procesos de clasificación de vegetación, se ha obtenido la cobertura de deforestación. Elaborado por Sala de Observación Bolivia - SoB - OTCA, en coordinación con la Dirección General de Gestión y Desarrollo Forestal (DGGDF) del Ministerio de Medio Ambiente y Agua (MMAyA) y Autoridad de Fiscalización y Control de Bosques y Tierra (ABT).

## Ficha técnica

- **Capa original:** `mdmaya:deforestacion_2016`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mdmaya.deforestacion_2016`](https://archive.org/details/geobolivia_mdmaya.deforestacion_2016)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mdmaya.deforestacion_2016) (`https://archive.org/details/geobolivia_mdmaya.deforestacion_2016`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
