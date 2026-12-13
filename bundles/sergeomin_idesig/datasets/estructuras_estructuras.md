---
type: "Dataset"
title: "estructuras"
description: "Capa vectorial estructuras:estructuras de Catálogo IDESIG de Sergeomin archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "sergeomin_idesig"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_sergeomin_idesig_estructuras_estructuras"
    title: "Ítem archivado en Archive.org (geodatosbolivia_sergeomin_idesig_estructuras_estructuras)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/estructuras_estructuras/metadata.json"
    title: "Metadatos de estructuras:estructuras en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/estructuras_estructuras/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "estructuras"
    alt_label:
      - "estructuras:estructuras"
      - "geodatosbolivia_sergeomin_idesig_estructuras_estructuras"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_sergeomin_idesig_estructuras_estructuras/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 466816
      sha256: "0d8328298e4cd2dd342eb05c606954a8419e9fe96420b8f793bd1ff4a62408eb"
    - ref: "https://archive.org/download/geodatosbolivia_sergeomin_idesig_estructuras_estructuras/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 945596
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/estructuras_estructuras/collection.json"
      format: "application/json"
      publisher:
        name: "Catálogo IDESIG de Sergeomin"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/estructuras_estructuras/datapackage.json"
      format: "application/json"
      publisher:
        name: "Catálogo IDESIG de Sergeomin"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/estructuras_estructuras/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.464908, -23.785107, -57.677166, -12.62297]
---

# estructuras

Capa vectorial estructuras:estructuras de Catálogo IDESIG de Sergeomin archivada en Archive.org.

## Ficha técnica

- **Capa original:** `estructuras:estructuras`[^metadata]
- **Fuente:** [Catálogo IDESIG de Sergeomin](../services/sergeomin_idesig.md)
- **Ítem Archive.org:** [`geodatosbolivia_sergeomin_idesig_estructuras_estructuras`](https://archive.org/details/geodatosbolivia_sergeomin_idesig_estructuras_estructuras)[^archive]
- **Fecha de archivado:** `2026-11-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 174
- **Extensión WGS84:** `[-69.464908, -23.785107, -57.677166, -12.62297]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/estructuras_estructuras/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_sergeomin_idesig_estructuras_estructuras) (`https://archive.org/details/geodatosbolivia_sergeomin_idesig_estructuras_estructuras`).
[^metadata]: Metadatos de estructuras:estructuras en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/estructuras_estructuras/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/estructuras_estructuras/datapackage.json`).
