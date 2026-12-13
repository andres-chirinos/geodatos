---
type: "Dataset"
title: "Plan Director Cuenca Río Rocha – Areas de Aporte"
description: "PDCRR (Plan Director de la Cuenca Río Rocha). Muestra la ubicación y la información relevante de las areas de aporte acuifero, en el marco del Plan Director de la Cuenca Río Rocha."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_area_aporte"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_area_aporte)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_area_aporte/metadata.json"
    title: "Metadatos de geonode:area_aporte en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_area_aporte/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Rocha – Areas de Aporte"
    alt_label:
      - "geonode:area_aporte"
      - "geodatosbolivia_mmaya_siarh_2_geonode_area_aporte"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_area_aporte/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5852
      sha256: "151072e02a08558467a24f56cb9f5b30d7982793fd2910d7c4a7005f99944789"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_area_aporte/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8561
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_area_aporte/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20210
      sha256: "d0a4cd6a6e1aad29ae776cdf68a28c974063890520ac0181c5e0acdff7cfd019"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_area_aporte/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_area_aporte/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_area_aporte/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.044573, -17.476611, -65.858705, -17.31529]
---

# Plan Director Cuenca Río Rocha – Areas de Aporte

PDCRR (Plan Director de la Cuenca Río Rocha). Muestra la ubicación y la información relevante de las areas de aporte acuifero, en el marco del Plan Director de la Cuenca Río Rocha.

## Ficha técnica

- **Capa original:** `geonode:area_aporte`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_area_aporte`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_area_aporte)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-66.044573, -17.476611, -65.858705, -17.31529]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_area_aporte/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_area_aporte) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_area_aporte`).
[^metadata]: Metadatos de geonode:area_aporte en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_area_aporte/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_area_aporte/datapackage.json`).
