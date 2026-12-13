---
type: "Dataset"
title: "Identificación de Áreas Deforestadas Período Seco 2015 - 2016, Bolivia 2017"
description: "Identifica las áreas deforestadas durante el período seco que comprende: Septiembre 2015 a agosto 2016, en el territorio nacional, se utilizaron imágenes de satélite Landsat 8 y realizando procesos de clasificación de vegetación, se ha obtenido la cobertura de deforestación. Elaborado en el marco d…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/mdmaya.deforest_2015_2016_periodoseco"
    title: "Ítem archivado en Archive.org (mdmaya.deforest_2015_2016_periodoseco)"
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
      es: "Identificación de Áreas Deforestadas Período Seco 2015 - 2016, Bolivia 2017"
    alt_label:
      - "mdmaya:deforest_2015_2016_periodoseco"
      - "mdmaya.deforest_2015_2016_periodoseco"
  distributions:
    - ref: "https://archive.org/download/mdmaya.deforest_2015_2016_periodoseco/mdmaya:deforest_2015_2016_periodoseco.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 30260078
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Identificación de Áreas Deforestadas Período Seco 2015 - 2016, Bolivia 2017

Identifica las áreas deforestadas durante el período seco que comprende: Septiembre 2015 a agosto 2016, en el territorio nacional,  se utilizaron imágenes de satélite Landsat 8 y realizando procesos de clasificación de vegetación, se ha obtenido la cobertura de deforestación.  Elaborado en el marco del Proyecto de “Monitoreo de la Deforestación en la Región Amazónica, 2da Fase” por la Sala de Observación Bolivia - SoB - OTCA, en coordinación con la Dirección General de Gestión y Desarrollo Forestal (DGGDF) del Ministerio de Medio Ambiente y Agua (MMAyA) y Autoridad de Fiscalización y Control de Bosques y Tierra (ABT).

## Ficha técnica

- **Capa original:** `mdmaya:deforest_2015_2016_periodoseco`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`mdmaya.deforest_2015_2016_periodoseco`](https://archive.org/details/mdmaya.deforest_2015_2016_periodoseco)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (mdmaya.deforest_2015_2016_periodoseco) (`https://archive.org/details/mdmaya.deforest_2015_2016_periodoseco`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
