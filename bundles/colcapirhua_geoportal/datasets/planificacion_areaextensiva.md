---
type: "Dataset"
title: "areaExtensiva"
description: "Área Extensiva del Gobierno Autónomo Municipal de Colcapirhua"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "colcapirhua_geoportal"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_colcapirhua_geoportal_planificacion_areaextensiva"
    title: "Ítem archivado en Archive.org (geodatosbolivia_colcapirhua_geoportal_planificacion_areaextensiva)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_areaextensiva/metadata.json"
    title: "Metadatos de Planificacion:areaExtensiva en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_areaextensiva/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "areaExtensiva"
    alt_label:
      - "Planificacion:areaExtensiva"
      - "geodatosbolivia_colcapirhua_geoportal_planificacion_areaextensiva"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_colcapirhua_geoportal_planificacion_areaextensiva/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11635
      sha256: "1b712afa0ea3065ca307506458234073319270a57291ac43aba7477c579b41f8"
    - ref: "https://archive.org/download/geodatosbolivia_colcapirhua_geoportal_planificacion_areaextensiva/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 31796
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_areaextensiva/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Gobierno Municipal de Colcapirhua"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_areaextensiva/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Gobierno Municipal de Colcapirhua"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_areaextensiva/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.256398, -17.411775, -66.207414, -17.366429]
---

# areaExtensiva

Área Extensiva del Gobierno Autónomo Municipal de Colcapirhua

## Ficha técnica

- **Capa original:** `Planificacion:areaExtensiva`[^metadata]
- **Fuente:** [Geoportal del Gobierno Municipal de Colcapirhua](../services/colcapirhua_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_colcapirhua_geoportal_planificacion_areaextensiva`](https://archive.org/details/geodatosbolivia_colcapirhua_geoportal_planificacion_areaextensiva)[^archive]
- **Fecha de archivado:** `2026-11-08`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 15
- **Extensión WGS84:** `[-66.256398, -17.411775, -66.207414, -17.366429]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_areaextensiva/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_colcapirhua_geoportal_planificacion_areaextensiva) (`https://archive.org/details/geodatosbolivia_colcapirhua_geoportal_planificacion_areaextensiva`).
[^metadata]: Metadatos de Planificacion:areaExtensiva en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_areaextensiva/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_areaextensiva/datapackage.json`).
