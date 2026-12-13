---
type: "Dataset"
title: "Tasa de Mortalidad Infantil 2010-2015, Bolivia"
description: "Muestra el número de niños que fallecen antes de cumplir el primer año de vida, por cada 1.000 nacidos vivos durante un año determinado. Elaborado con datos del Instituto Nacional de Estadística. Se usaron proyecciones de la Población por Departamentos, según sexo y grupos de edad, 2000-2030, provi…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_ine.Tasa_Mortalidad_Infantil2015"
    title: "Ítem archivado en Archive.org (geobolivia_ine.Tasa_Mortalidad_Infantil2015)"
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
      es: "Tasa de Mortalidad Infantil 2010-2015, Bolivia"
    alt_label:
      - "ine:Tasa_Mortalidad_Infantil2015"
      - "geobolivia_ine.Tasa_Mortalidad_Infantil2015"
  distributions:
    - ref: "https://archive.org/download/geobolivia_ine.Tasa_Mortalidad_Infantil2015/ine:Tasa_Mortalidad_Infantil2015.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3638504
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Tasa de Mortalidad Infantil 2010-2015, Bolivia

Muestra el número de niños que fallecen antes de cumplir el primer año de vida, por cada 1.000 nacidos vivos durante un año determinado. Elaborado con datos del Instituto Nacional de Estadística. Se usaron proyecciones de la Población por Departamentos, según sexo y grupos de edad, 2000-2030, provistos por el INE-UNFPA-CEPAL.

## Ficha técnica

- **Capa original:** `ine:Tasa_Mortalidad_Infantil2015`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_ine.Tasa_Mortalidad_Infantil2015`](https://archive.org/details/geobolivia_ine.Tasa_Mortalidad_Infantil2015)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_ine.Tasa_Mortalidad_Infantil2015) (`https://archive.org/details/geobolivia_ine.Tasa_Mortalidad_Infantil2015`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
