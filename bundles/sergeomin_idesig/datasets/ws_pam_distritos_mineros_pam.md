---
type: "Dataset"
title: "distritos_mineros_pam"
description: "Capa vectorial ws_pam:distritos_mineros_pam de Catálogo IDESIG de Sergeomin archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "sergeomin_idesig"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_sergeomin_idesig_ws_pam_distritos_mineros_pam"
    title: "Ítem archivado en Archive.org (geodatosbolivia_sergeomin_idesig_ws_pam_distritos_mineros_pam)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/ws_pam_distritos_mineros_pam/metadata.json"
    title: "Metadatos de ws_pam:distritos_mineros_pam en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/ws_pam_distritos_mineros_pam/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "distritos_mineros_pam"
    alt_label:
      - "ws_pam:distritos_mineros_pam"
      - "geodatosbolivia_sergeomin_idesig_ws_pam_distritos_mineros_pam"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_sergeomin_idesig_ws_pam_distritos_mineros_pam/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 813254
      sha256: "5dedac52bdb5668b51694126fa51f0b73f35c081414a6a131ae400bb2d2747a2"
    - ref: "https://archive.org/download/geodatosbolivia_sergeomin_idesig_ws_pam_distritos_mineros_pam/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1649545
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/ws_pam_distritos_mineros_pam/collection.json"
      format: "application/json"
      publisher:
        name: "Catálogo IDESIG de Sergeomin"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/ws_pam_distritos_mineros_pam/datapackage.json"
      format: "application/json"
      publisher:
        name: "Catálogo IDESIG de Sergeomin"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/ws_pam_distritos_mineros_pam/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.600644, -22.906128, -57.698454, -12.227249]
---

# distritos_mineros_pam

Capa vectorial ws_pam:distritos_mineros_pam de Catálogo IDESIG de Sergeomin archivada en Archive.org.

## Ficha técnica

- **Capa original:** `ws_pam:distritos_mineros_pam`[^metadata]
- **Fuente:** [Catálogo IDESIG de Sergeomin](../services/sergeomin_idesig.md)
- **Ítem Archive.org:** [`geodatosbolivia_sergeomin_idesig_ws_pam_distritos_mineros_pam`](https://archive.org/details/geodatosbolivia_sergeomin_idesig_ws_pam_distritos_mineros_pam)[^archive]
- **Fecha de archivado:** `2026-11-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 158
- **Extensión WGS84:** `[-69.600644, -22.906128, -57.698454, -12.227249]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/ws_pam_distritos_mineros_pam/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_sergeomin_idesig_ws_pam_distritos_mineros_pam) (`https://archive.org/details/geodatosbolivia_sergeomin_idesig_ws_pam_distritos_mineros_pam`).
[^metadata]: Metadatos de ws_pam:distritos_mineros_pam en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/ws_pam_distritos_mineros_pam/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/ws_pam_distritos_mineros_pam/datapackage.json`).
