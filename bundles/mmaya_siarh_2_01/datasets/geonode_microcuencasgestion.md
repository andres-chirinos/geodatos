---
type: "Dataset"
title: "Plan Director Cuenca Río Mizque - Microcuencas"
description: "PDCRM (Plan Director de la Cuenca Río Mizque). Muestra las microcuencas y la información relevante , en el marco del Plan Director de la Cuenca Río Mizque."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_microcuencasgestion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_microcuencasgestion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_microcuencasgestion/metadata.json"
    title: "Metadatos de geonode:microcuencasgestion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_microcuencasgestion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Mizque - Microcuencas"
    alt_label:
      - "geonode:microcuencasgestion"
      - "geodatosbolivia_mmaya_siarh_2_geonode_microcuencasgestion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_microcuencasgestion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 251493
      sha256: "3f74b91ee433283769c8896352aa9b679c435b9296821a51abcc344cfd556402"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_microcuencasgestion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 948140
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_microcuencasgestion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 174443
      sha256: "b141e2b8f0bf0a57fb61c5867c035d434ba738e743b91a7c757611d0bda3fe3c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_microcuencasgestion/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_microcuencasgestion/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_microcuencasgestion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.791126, -18.733675, -64.111536, -17.491004]
---

# Plan Director Cuenca Río Mizque - Microcuencas

PDCRM (Plan Director de la Cuenca Río Mizque). Muestra las microcuencas y la información relevante , en el marco del Plan Director de la Cuenca Río Mizque.

## Ficha técnica

- **Capa original:** `geonode:microcuencasgestion`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_microcuencasgestion`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_microcuencasgestion)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 234
- **Extensión WGS84:** `[-65.791126, -18.733675, -64.111536, -17.491004]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_microcuencasgestion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_microcuencasgestion) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_microcuencasgestion`).
[^metadata]: Metadatos de geonode:microcuencasgestion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_microcuencasgestion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_microcuencasgestion/datapackage.json`).
