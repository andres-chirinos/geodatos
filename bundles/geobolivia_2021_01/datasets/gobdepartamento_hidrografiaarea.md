---
type: "Dataset"
title: "Tarija - Hidrografia (Areas)"
description: "Plan Departamental de Ordenamiento Territorial Tarija 2006 - 2025"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_GobDepartamento.HidrografiaArea"
    title: "Ítem archivado en Archive.org (geobolivia_GobDepartamento.HidrografiaArea)"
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
      es: "Tarija - Hidrografia (Areas)"
    alt_label:
      - "GobDepartamento:HidrografiaArea"
      - "geobolivia_GobDepartamento.HidrografiaArea"
  distributions:
    - ref: "https://archive.org/download/geobolivia_GobDepartamento.HidrografiaArea/GobDepartamento:HidrografiaArea.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1170073
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Tarija - Hidrografia (Areas)

Plan Departamental de Ordenamiento Territorial Tarija 2006 - 2025

## Ficha técnica

- **Capa original:** `GobDepartamento:HidrografiaArea`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_GobDepartamento.HidrografiaArea`](https://archive.org/details/geobolivia_GobDepartamento.HidrografiaArea)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_GobDepartamento.HidrografiaArea) (`https://archive.org/details/geobolivia_GobDepartamento.HidrografiaArea`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
