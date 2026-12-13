---
type: "Dataset"
title: "Plan Director Cuenca Río Tupiza – Botaderos"
description: "PDCRT (Plan Director de la Cuenca Río Tupiza). Muestra la ubicación y la información relevante de los botaderos, en el marco del Plan Director de la Cuenca del Río Tupiza."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_botaderos_1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_botaderos_1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_botaderos_1/metadata.json"
    title: "Metadatos de geonode:botaderos_1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_botaderos_1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Tupiza – Botaderos"
    alt_label:
      - "geonode:botaderos_1"
      - "geodatosbolivia_mmaya_siarh_2_geonode_botaderos_1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_botaderos_1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6835
      sha256: "37b89f152c2549e233c0c0d5aa8970cdd9709f98282701691cfbe410e33df722"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_botaderos_1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1936
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_botaderos_1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18430
      sha256: "37ae868c14cb04970d769e97cf43806663fd5c1efbc317bd215179fed162257c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_botaderos_1/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_botaderos_1/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_botaderos_1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.173847, -21.463054, -65.724433, -21.206775]
---

# Plan Director Cuenca Río Tupiza – Botaderos

PDCRT (Plan Director de la Cuenca Río Tupiza). Muestra la ubicación y la información relevante de los botaderos, en el marco del Plan Director de la Cuenca del Río Tupiza.

## Ficha técnica

- **Capa original:** `geonode:botaderos_1`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_botaderos_1`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_botaderos_1)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-66.173847, -21.463054, -65.724433, -21.206775]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_botaderos_1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_botaderos_1) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_botaderos_1`).
[^metadata]: Metadatos de geonode:botaderos_1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_botaderos_1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_botaderos_1/datapackage.json`).
