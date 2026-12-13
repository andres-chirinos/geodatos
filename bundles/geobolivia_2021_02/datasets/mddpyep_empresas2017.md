---
type: "Dataset"
title: "Unidades Económicas 2015 a nivel municipal"
description: "Los mapas de límites municipales son de carácter referencial y considera la estimación de unidades Económicas en base a información de ASFI, INE, FUNDEMPRESA - Elaboración UDAPRO, datos elaborados el 2015."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mddpyep.empresas2017"
    title: "Ítem archivado en Archive.org (geobolivia_mddpyep.empresas2017)"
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
      es: "Unidades Económicas 2015 a nivel municipal"
    alt_label:
      - "mddpyep:empresas2017"
      - "geobolivia_mddpyep.empresas2017"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mddpyep.empresas2017/mddpyep:empresas2017.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 23181620
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Unidades Económicas 2015 a nivel municipal

Los mapas de límites municipales son de carácter referencial y considera la estimación de unidades Económicas en base a información de ASFI, INE, FUNDEMPRESA - Elaboración UDAPRO, datos elaborados el 2015.

## Ficha técnica

- **Capa original:** `mddpyep:empresas2017`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mddpyep.empresas2017`](https://archive.org/details/geobolivia_mddpyep.empresas2017)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mddpyep.empresas2017) (`https://archive.org/details/geobolivia_mddpyep.empresas2017`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
