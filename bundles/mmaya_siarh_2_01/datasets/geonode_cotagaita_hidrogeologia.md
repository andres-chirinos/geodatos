---
type: "Dataset"
title: "Plan Director Cuenca Río Cotagaita – Hidrogeologia"
description: "PDCRCo (Plan Director de la Cuenca Río Cotagaita). Muestra la información relevante de la hidrogeologia de la superficie de la cuenca en el marco del Plan Director de la Cuenca del Río Cotagaita."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cotagaita_hidrogeologia"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_cotagaita_hidrogeologia)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cotagaita_hidrogeologia/metadata.json"
    title: "Metadatos de geonode:cotagaita_hidrogeologia en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cotagaita_hidrogeologia/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Cotagaita – Hidrogeologia"
    alt_label:
      - "geonode:cotagaita_hidrogeologia"
      - "geodatosbolivia_mmaya_siarh_2_geonode_cotagaita_hidrogeologia"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cotagaita_hidrogeologia/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 432742
      sha256: "e2830ab05ab60eea7e574dd725ea79d4764c57e8dfa6333f4dec6b4df7ed7cc0"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cotagaita_hidrogeologia/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1041731
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cotagaita_hidrogeologia/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 192682
      sha256: "cf50a7da16dd040646d81dcf2ffd404abe3191a8fbd1afc77e25213ba5b86558"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cotagaita_hidrogeologia/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cotagaita_hidrogeologia/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cotagaita_hidrogeologia/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.369667, -21.375014, -65.416008, -20.295408]
---

# Plan Director Cuenca Río Cotagaita – Hidrogeologia

PDCRCo (Plan Director de la Cuenca Río Cotagaita). Muestra la información relevante de la hidrogeologia  de la superficie de la cuenca en el marco del Plan Director de la Cuenca del Río Cotagaita.

## Ficha técnica

- **Capa original:** `geonode:cotagaita_hidrogeologia`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_cotagaita_hidrogeologia`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cotagaita_hidrogeologia)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 101
- **Extensión WGS84:** `[-66.369667, -21.375014, -65.416008, -20.295408]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cotagaita_hidrogeologia/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_cotagaita_hidrogeologia) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cotagaita_hidrogeologia`).
[^metadata]: Metadatos de geonode:cotagaita_hidrogeologia en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cotagaita_hidrogeologia/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cotagaita_hidrogeologia/datapackage.json`).
