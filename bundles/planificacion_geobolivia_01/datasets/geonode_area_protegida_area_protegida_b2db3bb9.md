---
type: "Dataset"
title: "Área protegida área protegida"
description: "Capa geográfica publicada en el catálogo local de GeoBolivia."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_area_protegida_area_protegida_b2db3bb9"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_area_protegida_area_protegida_b2db3bb9)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_area_protegida_area_protegida_b2db3bb9/metadata.json"
    title: "Metadatos de geonode:area_protegida_area_protegida_b2db3bb9 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_area_protegida_area_protegida_b2db3bb9/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área protegida área protegida"
    alt_label:
      - "geonode:area_protegida_area_protegida_b2db3bb9"
      - "geodatosbolivia_planificacion_geobolivia_geonode_area_protegida_area_protegida_b2db3bb9"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_area_protegida_area_protegida_b2db3bb9/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8212
      sha256: "94f504a9169b3de18e2f484b29c2ae2da82d357290a2b6d784eec8f6ac0d5a7f"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_area_protegida_area_protegida_b2db3bb9/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 13499
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_area_protegida_area_protegida_b2db3bb9/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21547
      sha256: "e448a28b2ece7cc984cffcf09244c448c27b4a8976640d0212a73348f7e49ffe"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_area_protegida_area_protegida_b2db3bb9/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_area_protegida_area_protegida_b2db3bb9/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_area_protegida_area_protegida_b2db3bb9/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.130722, -22.095275, -65.176045, -21.760021]
---

# Área protegida área protegida

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:area_protegida_area_protegida_b2db3bb9`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_area_protegida_area_protegida_b2db3bb9`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_area_protegida_area_protegida_b2db3bb9)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-66.130722, -22.095275, -65.176045, -21.760021]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_area_protegida_area_protegida_b2db3bb9/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_area_protegida_area_protegida_b2db3bb9) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_area_protegida_area_protegida_b2db3bb9`).
[^metadata]: Metadatos de geonode:area_protegida_area_protegida_b2db3bb9 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_area_protegida_area_protegida_b2db3bb9/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_area_protegida_area_protegida_b2db3bb9/datapackage.json`).
