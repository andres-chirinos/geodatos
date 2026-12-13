---
type: "Dataset"
title: "Producción de ají"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_aji_02574f86"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_aji_02574f86)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aji_02574f86/metadata.json"
    title: "Metadatos de geonode:aji_02574f86 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aji_02574f86/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Producción de ají"
    alt_label:
      - "geonode:aji_02574f86"
      - "geodatosbolivia_planificacion_geobolivia_geonode_aji_02574f86"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_aji_02574f86/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 339167
      sha256: "9f187ce6d2de4f8660d77b60ea42dfae7fe45a54aa06817aaf38f6507eef6584"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_aji_02574f86/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 890315
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_aji_02574f86/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 86244
      sha256: "1c8a85e07f5b7317940551e0d9c861001a5f5237fd515732804bc7ef4010a5a4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aji_02574f86/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aji_02574f86/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aji_02574f86/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.046045, -21.003583, -63.661476, -18.614331]
---

# Producción de ají

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:aji_02574f86`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_aji_02574f86`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_aji_02574f86)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 11
- **Extensión WGS84:** `[-65.046045, -21.003583, -63.661476, -18.614331]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aji_02574f86/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_aji_02574f86) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_aji_02574f86`).
[^metadata]: Metadatos de geonode:aji_02574f86 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aji_02574f86/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_aji_02574f86/datapackage.json`).
