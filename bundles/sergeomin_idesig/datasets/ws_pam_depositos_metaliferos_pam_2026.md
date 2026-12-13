---
type: "Dataset"
title: "depositos_metaliferos_pam_2026"
description: "Capa vectorial ws_pam:depositos_metaliferos_pam_2026 de Catálogo IDESIG de Sergeomin archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "sergeomin_idesig"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_sergeomin_idesig_ws_pam_depositos_metaliferos_pam_2026"
    title: "Ítem archivado en Archive.org (geodatosbolivia_sergeomin_idesig_ws_pam_depositos_metaliferos_pam_2026)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/ws_pam_depositos_metaliferos_pam_2026/metadata.json"
    title: "Metadatos de ws_pam:depositos_metaliferos_pam_2026 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/ws_pam_depositos_metaliferos_pam_2026/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "depositos_metaliferos_pam_2026"
    alt_label:
      - "ws_pam:depositos_metaliferos_pam_2026"
      - "geodatosbolivia_sergeomin_idesig_ws_pam_depositos_metaliferos_pam_2026"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_sergeomin_idesig_ws_pam_depositos_metaliferos_pam_2026/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 121337
      sha256: "34c4709d2111c1834c1475981e384695e600f3107df874814b5550d8aa9b776c"
    - ref: "https://archive.org/download/geodatosbolivia_sergeomin_idesig_ws_pam_depositos_metaliferos_pam_2026/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 620983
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/ws_pam_depositos_metaliferos_pam_2026/collection.json"
      format: "application/json"
      publisher:
        name: "Catálogo IDESIG de Sergeomin"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/ws_pam_depositos_metaliferos_pam_2026/datapackage.json"
      format: "application/json"
      publisher:
        name: "Catálogo IDESIG de Sergeomin"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/ws_pam_depositos_metaliferos_pam_2026/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.538963, -22.799956, -57.833364, -9.692561]
---

# depositos_metaliferos_pam_2026

Capa vectorial ws_pam:depositos_metaliferos_pam_2026 de Catálogo IDESIG de Sergeomin archivada en Archive.org.

## Ficha técnica

- **Capa original:** `ws_pam:depositos_metaliferos_pam_2026`[^metadata]
- **Fuente:** [Catálogo IDESIG de Sergeomin](../services/sergeomin_idesig.md)
- **Ítem Archive.org:** [`geodatosbolivia_sergeomin_idesig_ws_pam_depositos_metaliferos_pam_2026`](https://archive.org/details/geodatosbolivia_sergeomin_idesig_ws_pam_depositos_metaliferos_pam_2026)[^archive]
- **Fecha de archivado:** `2026-11-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2165
- **Extensión WGS84:** `[-69.538963, -22.799956, -57.833364, -9.692561]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/ws_pam_depositos_metaliferos_pam_2026/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_sergeomin_idesig_ws_pam_depositos_metaliferos_pam_2026) (`https://archive.org/details/geodatosbolivia_sergeomin_idesig_ws_pam_depositos_metaliferos_pam_2026`).
[^metadata]: Metadatos de ws_pam:depositos_metaliferos_pam_2026 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/ws_pam_depositos_metaliferos_pam_2026/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/ws_pam_depositos_metaliferos_pam_2026/datapackage.json`).
