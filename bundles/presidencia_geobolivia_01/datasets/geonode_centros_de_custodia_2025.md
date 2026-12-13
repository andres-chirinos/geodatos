---
type: "Dataset"
title: "centros_de_custodia_2025"
description: "No abstract provided"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_centros_de_custodia_2025"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_centros_de_custodia_2025)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centros_de_custodia_2025/metadata.json"
    title: "Metadatos de geonode:centros_de_custodia_2025 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centros_de_custodia_2025/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "centros_de_custodia_2025"
    alt_label:
      - "geonode:centros_de_custodia_2025"
      - "geodatosbolivia_presidencia_geobolivia_geonode_centros_de_custodia_2025"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_centros_de_custodia_2025/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11019
      sha256: "1854b328def320d08aa312a06fec304ec983eaf1e91463b081094ef837f74349"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_centros_de_custodia_2025/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 24739
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centros_de_custodia_2025/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centros_de_custodia_2025/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centros_de_custodia_2025/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.729289, -21.507078, -60.982526, -11.235]
---

# centros_de_custodia_2025

No abstract provided

## Ficha técnica

- **Capa original:** `geonode:centros_de_custodia_2025`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_centros_de_custodia_2025`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_centros_de_custodia_2025)[^archive]
- **Fecha de archivado:** `2026-11-08`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 41
- **Extensión WGS84:** `[-68.729289, -21.507078, -60.982526, -11.235]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centros_de_custodia_2025/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_centros_de_custodia_2025) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_centros_de_custodia_2025`).
[^metadata]: Metadatos de geonode:centros_de_custodia_2025 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centros_de_custodia_2025/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_centros_de_custodia_2025/datapackage.json`).
