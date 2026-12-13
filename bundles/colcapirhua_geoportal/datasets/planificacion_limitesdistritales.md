---
type: "Dataset"
title: "limitesDistritales"
description: "Layer-Group type layer: Planificacion:limitesDistritales"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "colcapirhua_geoportal"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_colcapirhua_geoportal_planificacion_limitesdistritales"
    title: "Ítem archivado en Archive.org (geodatosbolivia_colcapirhua_geoportal_planificacion_limitesdistritales)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_limitesdistritales/metadata.json"
    title: "Metadatos de Planificacion:limitesDistritales en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_limitesdistritales/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "limitesDistritales"
    alt_label:
      - "Planificacion:limitesDistritales"
      - "geodatosbolivia_colcapirhua_geoportal_planificacion_limitesdistritales"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_colcapirhua_geoportal_planificacion_limitesdistritales/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9308
      sha256: "94f8d30ea35a5ffa40e298ef26d0d45e48f9f22d16f5d2d08d786d1747422f29"
    - ref: "https://archive.org/download/geodatosbolivia_colcapirhua_geoportal_planificacion_limitesdistritales/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 23080
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/colcapirhua_geoportal.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_limitesdistritales/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Gobierno Municipal de Colcapirhua"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_limitesdistritales/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Gobierno Municipal de Colcapirhua"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_limitesdistritales/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.255253, -17.429189, -66.207289, -17.349891]
---

# limitesDistritales

Layer-Group type layer: Planificacion:limitesDistritales

## Ficha técnica

- **Capa original:** `Planificacion:limitesDistritales`[^metadata]
- **Fuente:** [Geoportal del Gobierno Municipal de Colcapirhua](../services/colcapirhua_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_colcapirhua_geoportal_planificacion_limitesdistritales`](https://archive.org/details/geodatosbolivia_colcapirhua_geoportal_planificacion_limitesdistritales)[^archive]
- **Fecha de archivado:** `2026-11-08`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 10
- **Extensión WGS84:** `[-66.255253, -17.429189, -66.207289, -17.349891]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_limitesdistritales/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_colcapirhua_geoportal_planificacion_limitesdistritales) (`https://archive.org/details/geodatosbolivia_colcapirhua_geoportal_planificacion_limitesdistritales`).
[^metadata]: Metadatos de Planificacion:limitesDistritales en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_limitesdistritales/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_limitesdistritales/datapackage.json`).
