---
type: "Dataset"
title: "vole1msgm"
description: "Capa vectorial volcanes:vole1msgm de Catálogo IDESIG de Sergeomin archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "sergeomin_idesig"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_sergeomin_idesig_volcanes_vole1msgm"
    title: "Ítem archivado en Archive.org (geodatosbolivia_sergeomin_idesig_volcanes_vole1msgm)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/volcanes_vole1msgm/metadata.json"
    title: "Metadatos de volcanes:vole1msgm en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/volcanes_vole1msgm/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "vole1msgm"
    alt_label:
      - "volcanes:vole1msgm"
      - "geodatosbolivia_sergeomin_idesig_volcanes_vole1msgm"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_sergeomin_idesig_volcanes_vole1msgm/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 16390
      sha256: "920c66af1fe0ab34e08d29104f5a553d7fbf124a6c0b01aa9c90aba78f1e2324"
    - ref: "https://archive.org/download/geodatosbolivia_sergeomin_idesig_volcanes_vole1msgm/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 66989
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/sergeomin_idesig.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/volcanes_vole1msgm/collection.json"
      format: "application/json"
      publisher:
        name: "Catálogo IDESIG de Sergeomin"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/volcanes_vole1msgm/datapackage.json"
      format: "application/json"
      publisher:
        name: "Catálogo IDESIG de Sergeomin"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/volcanes_vole1msgm/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.56506, -22.901345, -66.792281, -17.190178]
---

# vole1msgm

Capa vectorial volcanes:vole1msgm de Catálogo IDESIG de Sergeomin archivada en Archive.org.

## Ficha técnica

- **Capa original:** `volcanes:vole1msgm`[^metadata]
- **Fuente:** [Catálogo IDESIG de Sergeomin](../services/sergeomin_idesig.md)
- **Ítem Archive.org:** [`geodatosbolivia_sergeomin_idesig_volcanes_vole1msgm`](https://archive.org/details/geodatosbolivia_sergeomin_idesig_volcanes_vole1msgm)[^archive]
- **Fecha de archivado:** `2026-11-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 293
- **Extensión WGS84:** `[-69.56506, -22.901345, -66.792281, -17.190178]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/volcanes_vole1msgm/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_sergeomin_idesig_volcanes_vole1msgm) (`https://archive.org/details/geodatosbolivia_sergeomin_idesig_volcanes_vole1msgm`).
[^metadata]: Metadatos de volcanes:vole1msgm en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/volcanes_vole1msgm/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/volcanes_vole1msgm/datapackage.json`).
