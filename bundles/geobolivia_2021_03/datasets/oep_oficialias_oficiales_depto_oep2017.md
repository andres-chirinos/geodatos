---
type: "Dataset"
title: "Cantidad de Oficialías y Oficiales de Registro Civil por Departamento, Bolivia 2017"
description: "Muestra la cantidad de oficialías y oficiales de registro civil en los 9 departamentos, la cantidad total de Oficialías de Registro es 1.105 y la cantidad de Oficiales de Registro Civil es 1.208. De los 339 municipios del país solo 276 tienen Oficiales de Registro Civil (ORC) y 63 sin ORC. Informac…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/oep.Oficialias_Oficiales_Depto_Oep2017"
    title: "Ítem archivado en Archive.org (oep.Oficialias_Oficiales_Depto_Oep2017)"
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
      es: "Cantidad de Oficialías y Oficiales de Registro Civil por Departamento, Bolivia 2017"
    alt_label:
      - "oep:Oficialias_Oficiales_Depto_Oep2017"
      - "oep.Oficialias_Oficiales_Depto_Oep2017"
  distributions:
    - ref: "https://archive.org/download/oep.Oficialias_Oficiales_Depto_Oep2017/oep:Oficialias_Oficiales_Depto_Oep2017.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4566755
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Cantidad de Oficialías y Oficiales de Registro Civil por Departamento, Bolivia 2017

Muestra la cantidad de oficialías y oficiales de registro civil en los 9 departamentos, la cantidad total de Oficialías de Registro es 1.105 y la cantidad de Oficiales de Registro Civil es 1.208. De los 339 municipios del país solo 276 tienen Oficiales de Registro Civil (ORC) y 63 sin ORC. Información obtenida de la rendición de cuentas del Órgano Electoral Plurinacional en base a los reportes de la unidad de inspectoría general del SERECI Nacional, a octubre de 2017.

## Ficha técnica

- **Capa original:** `oep:Oficialias_Oficiales_Depto_Oep2017`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`oep.Oficialias_Oficiales_Depto_Oep2017`](https://archive.org/details/oep.Oficialias_Oficiales_Depto_Oep2017)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (oep.Oficialias_Oficiales_Depto_Oep2017) (`https://archive.org/details/oep.Oficialias_Oficiales_Depto_Oep2017`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
