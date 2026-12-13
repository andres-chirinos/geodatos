---
type: "Dataset"
title: "Áreas de Operación de Empresas 2016"
description: "Elaborado por la Autoridad de fiscalización y control de Electricidad (AE) con datos actualizados a marzo del año 2016."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_autoridadelectricidad.area_operacion_empresas"
    title: "Ítem archivado en Archive.org (geobolivia_autoridadelectricidad.area_operacion_empresas)"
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
      es: "Áreas de Operación de Empresas 2016"
    alt_label:
      - "autoridadelectricidad:area_operacion_empresas"
      - "geobolivia_autoridadelectricidad.area_operacion_empresas"
  distributions:
    - ref: "https://archive.org/download/geobolivia_autoridadelectricidad.area_operacion_empresas/autoridadelectricidad:area_operacion_empresas.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5041296
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Áreas de Operación de Empresas 2016

Elaborado por la Autoridad de fiscalización y control de Electricidad (AE) con datos actualizados a marzo del año 2016.

## Ficha técnica

- **Capa original:** `autoridadelectricidad:area_operacion_empresas`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_autoridadelectricidad.area_operacion_empresas`](https://archive.org/details/geobolivia_autoridadelectricidad.area_operacion_empresas)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_autoridadelectricidad.area_operacion_empresas) (`https://archive.org/details/geobolivia_autoridadelectricidad.area_operacion_empresas`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
