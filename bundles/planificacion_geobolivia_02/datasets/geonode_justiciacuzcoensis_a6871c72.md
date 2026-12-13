---
type: "Dataset"
title: "Justiciacuzcoensis"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_justiciacuzcoensis_a6871c72"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_justiciacuzcoensis_a6871c72)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_justiciacuzcoensis_a6871c72/metadata.json"
    title: "Metadatos de geonode:justiciacuzcoensis_a6871c72 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_justiciacuzcoensis_a6871c72/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Justiciacuzcoensis"
    alt_label:
      - "geonode:justiciacuzcoensis_a6871c72"
      - "geodatosbolivia_planificacion_geobolivia_geonode_justiciacuzcoensis_a6871c72"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_justiciacuzcoensis_a6871c72/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4352
      sha256: "a1396149527ef64f5a38b994740a6927bcad58bb6cd0407697f5c741e7ede785"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_justiciacuzcoensis_a6871c72/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 31792
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_justiciacuzcoensis_a6871c72/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21787
      sha256: "e14fbf6b6f2c47f4d4a1ff5963f7ed4cc97e3547873a21d420f797d46a46af65"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_justiciacuzcoensis_a6871c72/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_justiciacuzcoensis_a6871c72/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_justiciacuzcoensis_a6871c72/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-70.599994, -11.466664, -68.974994, -10.599997]
---

# Justiciacuzcoensis

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:justiciacuzcoensis_a6871c72`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_justiciacuzcoensis_a6871c72`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_justiciacuzcoensis_a6871c72)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-70.599994, -11.466664, -68.974994, -10.599997]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_justiciacuzcoensis_a6871c72/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_justiciacuzcoensis_a6871c72) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_justiciacuzcoensis_a6871c72`).
[^metadata]: Metadatos de geonode:justiciacuzcoensis_a6871c72 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_justiciacuzcoensis_a6871c72/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_justiciacuzcoensis_a6871c72/datapackage.json`).
