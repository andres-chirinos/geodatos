---
type: "Dataset"
title: "Centros de Acogida SEDEGES, Departamento de La Paz 2018"
description: "Localización de los centros de acogida que administra el Servicio Departamental de Gestión de Social (SEDEGES), dato actualizado a julio 2018"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/GobDepartamento.centro_acogida_lpz2018"
    title: "Ítem archivado en Archive.org (GobDepartamento.centro_acogida_lpz2018)"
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
      es: "Centros de Acogida SEDEGES, Departamento de La Paz 2018"
    alt_label:
      - "GobDepartamento:centro_acogida_lpz2018"
      - "GobDepartamento.centro_acogida_lpz2018"
  distributions:
    - ref: "https://archive.org/download/GobDepartamento.centro_acogida_lpz2018/GobDepartamento:centro_acogida_lpz2018.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5855
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Centros de Acogida SEDEGES, Departamento de La Paz 2018

Localización de los centros de acogida que administra el Servicio Departamental de Gestión de Social  (SEDEGES), dato actualizado a julio 2018

## Ficha técnica

- **Capa original:** `GobDepartamento:centro_acogida_lpz2018`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`GobDepartamento.centro_acogida_lpz2018`](https://archive.org/details/GobDepartamento.centro_acogida_lpz2018)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (GobDepartamento.centro_acogida_lpz2018) (`https://archive.org/details/GobDepartamento.centro_acogida_lpz2018`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
