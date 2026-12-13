---
type: "Dataset"
title: "Proyecto riego inversion 05/03/2018"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_proyecto_riego_inversion_05032018_a5915a76"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_proyecto_riego_inversion_05032018_a5915a76)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyecto_riego_inversion_05032018_a5915a76/metadata.json"
    title: "Metadatos de geonode:proyecto_riego_inversion_05032018_a5915a76 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyecto_riego_inversion_05032018_a5915a76/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Proyecto riego inversion 05/03/2018"
    alt_label:
      - "geonode:proyecto_riego_inversion_05032018_a5915a76"
      - "geodatosbolivia_planificacion_geobolivia_geonode_proyecto_riego_inversion_05032018_a5915a76"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_proyecto_riego_inversion_05032018_a5915a76/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 101701
      sha256: "ecc2b21334a8caba1ed11d5737c0e44631033cc651b9a05cb5d3e99e1fc3848f"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_proyecto_riego_inversion_05032018_a5915a76/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 704337
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_proyecto_riego_inversion_05032018_a5915a76/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 59144
      sha256: "048d4d61ef6ec976677800fed27860684ad56b191a70d26161271e3c654ee1fb"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyecto_riego_inversion_05032018_a5915a76/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyecto_riego_inversion_05032018_a5915a76/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyecto_riego_inversion_05032018_a5915a76/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.530126, -22.705939, -61.807933, -14.796682]
---

# Proyecto riego inversion 05/03/2018

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:proyecto_riego_inversion_05032018_a5915a76`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_proyecto_riego_inversion_05032018_a5915a76`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_proyecto_riego_inversion_05032018_a5915a76)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1398
- **Extensión WGS84:** `[-69.530126, -22.705939, -61.807933, -14.796682]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyecto_riego_inversion_05032018_a5915a76/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_proyecto_riego_inversion_05032018_a5915a76) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_proyecto_riego_inversion_05032018_a5915a76`).
[^metadata]: Metadatos de geonode:proyecto_riego_inversion_05032018_a5915a76 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyecto_riego_inversion_05032018_a5915a76/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_proyecto_riego_inversion_05032018_a5915a76/datapackage.json`).
