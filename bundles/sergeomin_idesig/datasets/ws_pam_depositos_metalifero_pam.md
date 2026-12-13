---
type: "Dataset"
title: "depositos_metalifero_pam"
description: "Capa vectorial ws_pam:depositos_metalifero_pam de Catálogo IDESIG de Sergeomin archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "sergeomin_idesig"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_sergeomin_idesig_ws_pam_depositos_metalifero_pam"
    title: "Ítem archivado en Archive.org (geodatosbolivia_sergeomin_idesig_ws_pam_depositos_metalifero_pam)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/ws_pam_depositos_metalifero_pam/metadata.json"
    title: "Metadatos de ws_pam:depositos_metalifero_pam en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/ws_pam_depositos_metalifero_pam/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "depositos_metalifero_pam"
    alt_label:
      - "ws_pam:depositos_metalifero_pam"
      - "geodatosbolivia_sergeomin_idesig_ws_pam_depositos_metalifero_pam"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_sergeomin_idesig_ws_pam_depositos_metalifero_pam/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 96786
      sha256: "95010745bf56644bd665c403e534f6b33d3d740b5bd923b3ec1d70e33fcabc4e"
    - ref: "https://archive.org/download/geodatosbolivia_sergeomin_idesig_ws_pam_depositos_metalifero_pam/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 575086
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/ws_pam_depositos_metalifero_pam/collection.json"
      format: "application/json"
      publisher:
        name: "Catálogo IDESIG de Sergeomin"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/ws_pam_depositos_metalifero_pam/datapackage.json"
      format: "application/json"
      publisher:
        name: "Catálogo IDESIG de Sergeomin"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/ws_pam_depositos_metalifero_pam/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.538963, -22.799956, -57.833364, -9.692561]
---

# depositos_metalifero_pam

Capa vectorial ws_pam:depositos_metalifero_pam de Catálogo IDESIG de Sergeomin archivada en Archive.org.

## Ficha técnica

- **Capa original:** `ws_pam:depositos_metalifero_pam`[^metadata]
- **Fuente:** [Catálogo IDESIG de Sergeomin](../services/sergeomin_idesig.md)
- **Ítem Archive.org:** [`geodatosbolivia_sergeomin_idesig_ws_pam_depositos_metalifero_pam`](https://archive.org/details/geodatosbolivia_sergeomin_idesig_ws_pam_depositos_metalifero_pam)[^archive]
- **Fecha de archivado:** `2026-11-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2165
- **Extensión WGS84:** `[-69.538963, -22.799956, -57.833364, -9.692561]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/ws_pam_depositos_metalifero_pam/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_sergeomin_idesig_ws_pam_depositos_metalifero_pam) (`https://archive.org/details/geodatosbolivia_sergeomin_idesig_ws_pam_depositos_metalifero_pam`).
[^metadata]: Metadatos de ws_pam:depositos_metalifero_pam en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/ws_pam_depositos_metalifero_pam/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/ws_pam_depositos_metalifero_pam/datapackage.json`).
