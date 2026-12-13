---
type: "Dataset"
title: "Cerro Ticani - GAM La Paz"
description: "Información geográfica del Cerro Ticani, creado a través de la Ordenanza Municipal Nº 147/2000 HAM - HCM 117/2000, declarado como patrimonio natural paisajístico del Municipio de La Paz para su conservación y protección."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_cerroticani_fc247bdb"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mmaya_cerroticani_fc247bdb)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_cerroticani_fc247bdb/metadata.json"
    title: "Metadatos de geonode:mmaya_cerroticani_fc247bdb en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_cerroticani_fc247bdb/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cerro Ticani - GAM La Paz"
    alt_label:
      - "geonode:mmaya_cerroticani_fc247bdb"
      - "geodatosbolivia_planificacion_geobolivia_geonode_mmaya_cerroticani_fc247bdb"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_cerroticani_fc247bdb/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5195
      sha256: "68f504bb080d36881f9df1a1122533d2bae253e9177f3d1b652a4396d7bc6b3a"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_cerroticani_fc247bdb/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1253
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_cerroticani_fc247bdb/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 16854
      sha256: "d015fccd4f28b6364d4d6e8168ccb43e9e24545399fd95b44cac010d484b530d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_cerroticani_fc247bdb/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_cerroticani_fc247bdb/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_cerroticani_fc247bdb/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.060228, -16.529354, -68.050155, -16.522633]
---

# Cerro Ticani - GAM La Paz

Información geográfica del Cerro Ticani, creado a través de la Ordenanza Municipal Nº 147/2000 HAM - HCM 117/2000, declarado como patrimonio natural paisajístico del Municipio de La Paz para su conservación y protección.

## Ficha técnica

- **Capa original:** `geonode:mmaya_cerroticani_fc247bdb`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_mmaya_cerroticani_fc247bdb`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_cerroticani_fc247bdb)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.060228, -16.529354, -68.050155, -16.522633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_cerroticani_fc247bdb/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mmaya_cerroticani_fc247bdb) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mmaya_cerroticani_fc247bdb`).
[^metadata]: Metadatos de geonode:mmaya_cerroticani_fc247bdb en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_cerroticani_fc247bdb/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mmaya_cerroticani_fc247bdb/datapackage.json`).
