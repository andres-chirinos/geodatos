---
type: "Dataset"
title: "Ingreso Per Cápita por Hogar 2017, Bolivia"
description: "Muestra el ingreso promedio por cada individuo dentro de un hogar en monto de Bolivianos (Bs.). Por ejemplo, en un hogar compuesto por 5 integrantes, con un ingreso de Bs. 1000, cada individuo tiene un ingreso percápita de Bs. 200. Fue elaborado con información del Instituto Nacional de Estadística…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/ine.Ingreso_Hogar_Depto2017"
    title: "Ítem archivado en Archive.org (ine.Ingreso_Hogar_Depto2017)"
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
      es: "Ingreso Per Cápita por Hogar 2017, Bolivia"
    alt_label:
      - "ine:Ingreso_Hogar_Depto2017"
      - "ine.Ingreso_Hogar_Depto2017"
  distributions:
    - ref: "https://archive.org/download/ine.Ingreso_Hogar_Depto2017/ine:Ingreso_Hogar_Depto2017.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3944720
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Ingreso Per Cápita por Hogar 2017, Bolivia

Muestra el ingreso promedio por cada individuo dentro de un hogar en monto de Bolivianos (Bs.). Por ejemplo, en un hogar compuesto por 5 integrantes, con un ingreso de Bs. 1000, cada individuo tiene un ingreso percápita de Bs. 200. Fue elaborado con información del Instituto Nacional de Estadística, quien usó la Encuesta de Hogares del año 2017

## Ficha técnica

- **Capa original:** `ine:Ingreso_Hogar_Depto2017`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`ine.Ingreso_Hogar_Depto2017`](https://archive.org/details/ine.Ingreso_Hogar_Depto2017)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (ine.Ingreso_Hogar_Depto2017) (`https://archive.org/details/ine.Ingreso_Hogar_Depto2017`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
