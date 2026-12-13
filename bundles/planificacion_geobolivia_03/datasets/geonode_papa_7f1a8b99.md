---
type: "Dataset"
title: "Papa"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_papa_7f1a8b99"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_papa_7f1a8b99)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_papa_7f1a8b99/metadata.json"
    title: "Metadatos de geonode:papa_7f1a8b99 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_papa_7f1a8b99/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Papa"
    alt_label:
      - "geonode:papa_7f1a8b99"
      - "geodatosbolivia_planificacion_geobolivia_geonode_papa_7f1a8b99"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_papa_7f1a8b99/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5204219
      sha256: "c570de744e9b7275fe262a49350fd0a2f9311264a335e7a73e4daa24d2d4ba88"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_papa_7f1a8b99/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 15826994
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_papa_7f1a8b99/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 803821
      sha256: "c87e909031e48eff1bc8e3d5945d6d050f8656f78eef7a228c3f69eec8f0cfae"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_papa_7f1a8b99/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_papa_7f1a8b99/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_papa_7f1a8b99/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.469058, -22.906453, -62.192047, -14.110736]
---

# Papa

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:papa_7f1a8b99`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_papa_7f1a8b99`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_papa_7f1a8b99)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 222
- **Extensión WGS84:** `[-69.469058, -22.906453, -62.192047, -14.110736]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_papa_7f1a8b99/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_papa_7f1a8b99) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_papa_7f1a8b99`).
[^metadata]: Metadatos de geonode:papa_7f1a8b99 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_papa_7f1a8b99/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_papa_7f1a8b99/datapackage.json`).
