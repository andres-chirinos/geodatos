---
type: "Dataset"
title: "Capa de prueba"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_prueba_53c93769"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_prueba_53c93769)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_prueba_53c93769/metadata.json"
    title: "Metadatos de geonode:prueba_53c93769 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_prueba_53c93769/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Capa de prueba"
    alt_label:
      - "geonode:prueba_53c93769"
      - "geodatosbolivia_planificacion_geobolivia_geonode_prueba_53c93769"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_prueba_53c93769/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 622998
      sha256: "e8facd8eb72b01dcd1c22240d289a767ba96ea88ac504f8d6196a9b34a6da180"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_prueba_53c93769/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7663484
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_prueba_53c93769/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 213722
      sha256: "f8893db33f45a745a4a554f8a763eb9772f2b1863a9c0c3bb81454b2d1286e3f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_prueba_53c93769/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_prueba_53c93769/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_prueba_53c93769/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.569824, -22.852826, -57.710361, -9.704484]
---

# Capa de prueba

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:prueba_53c93769`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_prueba_53c93769`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_prueba_53c93769)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9254
- **Extensión WGS84:** `[-69.569824, -22.852826, -57.710361, -9.704484]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_prueba_53c93769/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_prueba_53c93769) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_prueba_53c93769`).
[^metadata]: Metadatos de geonode:prueba_53c93769 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_prueba_53c93769/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_prueba_53c93769/datapackage.json`).
