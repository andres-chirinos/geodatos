---
type: "Dataset"
title: "Vías - GAM Tupiza"
description: "Información Geográfica de las vías de acceso que se encuentra al interior del Área Protegida Municipal (APM) \"Eco Parque Encantado - Monumento Natural\" del municipio de Tupiza."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_vias_tupiza_a9736e4c"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mmaya_vias_tupiza_a9736e4c)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_vias_tupiza_a9736e4c/metadata.json"
    title: "Metadatos de geonode:mmaya_vias_tupiza_a9736e4c en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_vias_tupiza_a9736e4c/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Vías - GAM Tupiza"
    alt_label:
      - "geonode:mmaya_vias_tupiza_a9736e4c"
      - "geodatosbolivia_planificacion_geobolivia_geonode_mmaya_vias_tupiza_a9736e4c"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_vias_tupiza_a9736e4c/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 44136
      sha256: "64d16b67c30daf0a35146274fe0655f91d21e28cf9677810646528aa402b9274"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_vias_tupiza_a9736e4c/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 123021
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_vias_tupiza_a9736e4c/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 40078
      sha256: "fe42cd6f912cf7d64a0a056d91082e50440e377dd24d0200d3677b5307ddc790"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_vias_tupiza_a9736e4c/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_vias_tupiza_a9736e4c/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_vias_tupiza_a9736e4c/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.797492, -21.550023, -65.716207, -21.415458]
---

# Vías - GAM Tupiza

Información Geográfica de las vías de acceso que se encuentra al interior del Área Protegida Municipal (APM) "Eco Parque Encantado - Monumento Natural" del municipio de Tupiza.

## Ficha técnica

- **Capa original:** `geonode:mmaya_vias_tupiza_a9736e4c`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_mmaya_vias_tupiza_a9736e4c`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_vias_tupiza_a9736e4c)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 28
- **Extensión WGS84:** `[-65.797492, -21.550023, -65.716207, -21.415458]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_vias_tupiza_a9736e4c/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mmaya_vias_tupiza_a9736e4c) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_vias_tupiza_a9736e4c`).
[^metadata]: Metadatos de geonode:mmaya_vias_tupiza_a9736e4c en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_vias_tupiza_a9736e4c/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_vias_tupiza_a9736e4c/datapackage.json`).
