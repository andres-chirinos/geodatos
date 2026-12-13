---
type: "Dataset"
title: "Plan Director Cuenca Katari y Lago Menor del Titicaca - Depósitos Metalúrgicos"
description: "PDCKyLMT (Plan Director Cuenca Katari y Lago Menor del Titicaca). Muestra la ubicación y la información relevante de depositos metalogeneticos, en el marco del Plan Director Cuenca Katari y Lago Menor del Titicaca."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mmaya_siarh_2"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_depositosmetalogeneticos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_depositosmetalogeneticos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_depositosmetalogeneticos/metadata.json"
    title: "Metadatos de geonode:depositosmetalogeneticos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_depositosmetalogeneticos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Katari y Lago Menor del Titicaca - Depósitos Metalúrgicos"
    alt_label:
      - "geonode:depositosmetalogeneticos"
      - "geodatosbolivia_mmaya_siarh_2_geonode_depositosmetalogeneticos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_depositosmetalogeneticos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11300
      sha256: "aef197e95e710f29b78f954a8bd89d45c2f35bb8f879c9746c3f36a2e97ca0f2"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_depositosmetalogeneticos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 24408
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_depositosmetalogeneticos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 29234
      sha256: "38d6f13090215f0667e2281af2c094c357bed1e863a8207a0e58c890820dc0bc"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mmaya_siarh_2.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_depositosmetalogeneticos/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_depositosmetalogeneticos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_depositosmetalogeneticos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.098885, -16.889113, -68.082711, -16.091338]
---

# Plan Director Cuenca Katari y Lago Menor del Titicaca - Depósitos Metalúrgicos

PDCKyLMT (Plan Director Cuenca Katari y Lago Menor del Titicaca). Muestra la ubicación y la información relevante de depositos metalogeneticos, en el marco del Plan Director Cuenca Katari y Lago Menor del Titicaca.

## Ficha técnica

- **Capa original:** `geonode:depositosmetalogeneticos`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_depositosmetalogeneticos`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_depositosmetalogeneticos)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 24
- **Extensión WGS84:** `[-69.098885, -16.889113, -68.082711, -16.091338]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_depositosmetalogeneticos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_depositosmetalogeneticos) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_depositosmetalogeneticos`).
[^metadata]: Metadatos de geonode:depositosmetalogeneticos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_depositosmetalogeneticos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_depositosmetalogeneticos/datapackage.json`).
