---
type: "Dataset"
title: "Plan Director Cuenca Río Rocha – Isoyetas"
description: "PDCRR (Plan Director de la Cuenca Río Rocha). Muestra las lineas Isoyetas y la información relevante, en el marco del Plan Director de la Cuenca Río Rocha."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_isoyetas_1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_isoyetas_1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_isoyetas_1/metadata.json"
    title: "Metadatos de geonode:isoyetas_1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_isoyetas_1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Rocha – Isoyetas"
    alt_label:
      - "geonode:isoyetas_1"
      - "geodatosbolivia_mmaya_siarh_2_geonode_isoyetas_1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_isoyetas_1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 29368
      sha256: "47210e2ebb951fb69f2bc7b9548661d0f0ed433a7bdd9acdf64c023ab6e6b0a9"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_isoyetas_1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 67116
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_isoyetas_1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 52944
      sha256: "47d198a04b09391a9d5ad87b96e7f8e69b662e4a5a1fdad64c34d01f387d40b2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_isoyetas_1/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_isoyetas_1/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_isoyetas_1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.517889, -17.859266, -65.574588, -17.233986]
---

# Plan Director Cuenca Río Rocha – Isoyetas

PDCRR (Plan Director de la Cuenca Río Rocha). Muestra las lineas Isoyetas y la información relevante, en el marco del Plan Director de la Cuenca Río Rocha.

## Ficha técnica

- **Capa original:** `geonode:isoyetas_1`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_isoyetas_1`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_isoyetas_1)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 65
- **Extensión WGS84:** `[-66.517889, -17.859266, -65.574588, -17.233986]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_isoyetas_1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_isoyetas_1) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_isoyetas_1`).
[^metadata]: Metadatos de geonode:isoyetas_1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_isoyetas_1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_isoyetas_1/datapackage.json`).
