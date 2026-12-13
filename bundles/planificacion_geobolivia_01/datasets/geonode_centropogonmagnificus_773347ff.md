---
type: "Dataset"
title: "Centropogonmagnificus"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_centropogonmagnificus_773347ff"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_centropogonmagnificus_773347ff)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centropogonmagnificus_773347ff/metadata.json"
    title: "Metadatos de geonode:centropogonmagnificus_773347ff en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centropogonmagnificus_773347ff/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Centropogonmagnificus"
    alt_label:
      - "geonode:centropogonmagnificus_773347ff"
      - "geodatosbolivia_planificacion_geobolivia_geonode_centropogonmagnificus_773347ff"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_centropogonmagnificus_773347ff/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3678
      sha256: "fe037ee7f1ed94231729dc694ab75434c3560c23f8a3b8704dbf5ab17ba33108"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_centropogonmagnificus_773347ff/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 19263
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_centropogonmagnificus_773347ff/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18666
      sha256: "5c13da4259d73198929f86ccd3d18737da084cc9b0a6278cb4edcf7c26579f6f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centropogonmagnificus_773347ff/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centropogonmagnificus_773347ff/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centropogonmagnificus_773347ff/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.916661, -16.774998, -67.291661, -16.208331]
---

# Centropogonmagnificus

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:centropogonmagnificus_773347ff`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_centropogonmagnificus_773347ff`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_centropogonmagnificus_773347ff)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 48
- **Extensión WGS84:** `[-67.916661, -16.774998, -67.291661, -16.208331]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centropogonmagnificus_773347ff/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_centropogonmagnificus_773347ff) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_centropogonmagnificus_773347ff`).
[^metadata]: Metadatos de geonode:centropogonmagnificus_773347ff en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centropogonmagnificus_773347ff/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_centropogonmagnificus_773347ff/datapackage.json`).
