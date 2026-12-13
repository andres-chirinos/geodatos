---
type: "Dataset"
title: "250000 - IGM"
description: "Cobertura de hojas topográficas del territorio nacional, elaborado en la sección de cartografía del Instituto Geográfico Militar – IGM Bolivia, en base a la distribución de hojas topográficas generadas a escala 1:250000 en el año 2003."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_indicehojastopograficas250000_611fdba9"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_indicehojastopograficas250000_611fdba9)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_indicehojastopograficas250000_611fdba9/metadata.json"
    title: "Metadatos de geonode:indicehojastopograficas250000_611fdba9 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_indicehojastopograficas250000_611fdba9/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "250000 - IGM"
    alt_label:
      - "geonode:indicehojastopograficas250000_611fdba9"
      - "geodatosbolivia_planificacion_geobolivia_geonode_indicehojastopograficas250000_611fdba9"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_indicehojastopograficas250000_611fdba9/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9859
      sha256: "2cc1662d0afcafeaf19337897f9822309172ccac88dc1dec6231d97a12212f4d"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_indicehojastopograficas250000_611fdba9/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 44083
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_indicehojastopograficas250000_611fdba9/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 45713
      sha256: "7fb8bff66fe41a5ea48d951f1ca2711f60569ffdd26b06b5e928c9d603232828"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_indicehojastopograficas250000_611fdba9/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_indicehojastopograficas250000_611fdba9/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_indicehojastopograficas250000_611fdba9/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-70.499841, -23.003942, -56.999046, -9.00378]
---

# 250000 - IGM

Cobertura de hojas topográficas del territorio nacional, elaborado en la sección de cartografía del Instituto Geográfico Militar – IGM Bolivia, en base a la distribución de hojas topográficas generadas a escala 1:250000 en el año 2003.

## Ficha técnica

- **Capa original:** `geonode:indicehojastopograficas250000_611fdba9`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_indicehojastopograficas250000_611fdba9`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_indicehojastopograficas250000_611fdba9)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 88
- **Extensión WGS84:** `[-70.499841, -23.003942, -56.999046, -9.00378]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_indicehojastopograficas250000_611fdba9/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_indicehojastopograficas250000_611fdba9) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_indicehojastopograficas250000_611fdba9`).
[^metadata]: Metadatos de geonode:indicehojastopograficas250000_611fdba9 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_indicehojastopograficas250000_611fdba9/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_indicehojastopograficas250000_611fdba9/datapackage.json`).
