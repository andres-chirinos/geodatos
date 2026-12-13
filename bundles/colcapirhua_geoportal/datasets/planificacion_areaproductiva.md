---
type: "Dataset"
title: "areaProductiva"
description: "Área Productiva del Gobierno Autónomo Municipal de Colcapirhua"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "colcapirhua_geoportal"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_colcapirhua_geoportal_planificacion_areaproductiva"
    title: "Ítem archivado en Archive.org (geodatosbolivia_colcapirhua_geoportal_planificacion_areaproductiva)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_areaproductiva/metadata.json"
    title: "Metadatos de Planificacion:areaProductiva en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_areaproductiva/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "areaProductiva"
    alt_label:
      - "Planificacion:areaProductiva"
      - "geodatosbolivia_colcapirhua_geoportal_planificacion_areaproductiva"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_colcapirhua_geoportal_planificacion_areaproductiva/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 12257
      sha256: "8ae5639ef0b79d6005324537c9a785720b7e150e57d1ceaa4a1e1a0d0248879a"
    - ref: "https://archive.org/download/geodatosbolivia_colcapirhua_geoportal_planificacion_areaproductiva/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 33628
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_areaproductiva/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Gobierno Municipal de Colcapirhua"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_areaproductiva/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Gobierno Municipal de Colcapirhua"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_areaproductiva/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.250893, -17.412563, -66.217614, -17.358613]
---

# areaProductiva

Área Productiva del Gobierno Autónomo Municipal de Colcapirhua

## Ficha técnica

- **Capa original:** `Planificacion:areaProductiva`[^metadata]
- **Fuente:** [Geoportal del Gobierno Municipal de Colcapirhua](../services/colcapirhua_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_colcapirhua_geoportal_planificacion_areaproductiva`](https://archive.org/details/geodatosbolivia_colcapirhua_geoportal_planificacion_areaproductiva)[^archive]
- **Fecha de archivado:** `2026-11-08`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 7
- **Extensión WGS84:** `[-66.250893, -17.412563, -66.217614, -17.358613]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_areaproductiva/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_colcapirhua_geoportal_planificacion_areaproductiva) (`https://archive.org/details/geodatosbolivia_colcapirhua_geoportal_planificacion_areaproductiva`).
[^metadata]: Metadatos de Planificacion:areaProductiva en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_areaproductiva/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_areaproductiva/datapackage.json`).
