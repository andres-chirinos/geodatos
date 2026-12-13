---
type: "Dataset"
title: "Reporte especies"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_reporte_especies_fc38c9e2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_reporte_especies_fc38c9e2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_reporte_especies_fc38c9e2/metadata.json"
    title: "Metadatos de geonode:reporte_especies_fc38c9e2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_reporte_especies_fc38c9e2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Reporte especies"
    alt_label:
      - "geonode:reporte_especies_fc38c9e2"
      - "geodatosbolivia_planificacion_geobolivia_geonode_reporte_especies_fc38c9e2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_reporte_especies_fc38c9e2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4031
      sha256: "ff76c9073d55039d853f5a9d5dddf3c0341d013b7f975bd8001110bc5ee7b504"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_reporte_especies_fc38c9e2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 782
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_reporte_especies_fc38c9e2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 16685
      sha256: "6f8b6bab632144170c497be2d8010e4bdbf1f5c8da13d937481b400c6674e552"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_reporte_especies_fc38c9e2/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_reporte_especies_fc38c9e2/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_reporte_especies_fc38c9e2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.308083, -17.318167, -63.308083, -17.318167]
---

# Reporte especies

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:reporte_especies_fc38c9e2`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_reporte_especies_fc38c9e2`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_reporte_especies_fc38c9e2)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-63.308083, -17.318167, -63.308083, -17.318167]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_reporte_especies_fc38c9e2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_reporte_especies_fc38c9e2) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_reporte_especies_fc38c9e2`).
[^metadata]: Metadatos de geonode:reporte_especies_fc38c9e2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_reporte_especies_fc38c9e2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_reporte_especies_fc38c9e2/datapackage.json`).
