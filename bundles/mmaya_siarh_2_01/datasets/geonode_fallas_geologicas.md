---
type: "Dataset"
title: "Plan Director Cuenca Río Rocha – Fallas Geologicas"
description: "PDCRR (Plan Director de la Cuenca Río Rocha). Muestra la información relevante de las fallas geologicas, en el marco del Plan Director de la Cuenca Río Rocha."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_fallas_geologicas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_fallas_geologicas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_fallas_geologicas/metadata.json"
    title: "Metadatos de geonode:fallas_geologicas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_fallas_geologicas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Rocha – Fallas Geologicas"
    alt_label:
      - "geonode:fallas_geologicas"
      - "geodatosbolivia_mmaya_siarh_2_geonode_fallas_geologicas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_fallas_geologicas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 31138
      sha256: "4a658ab600bfd4ee38702f6a075346fd25459dad1f8013ce52fdef73a8a619c9"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_fallas_geologicas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 60933
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_fallas_geologicas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 63919
      sha256: "b2a8aef03dd13b0a1447aa9c52363e33aaf06d10b3bf85f8c30391ae8e9c3dd0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_fallas_geologicas/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_fallas_geologicas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_fallas_geologicas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.515705, -17.865453, -65.58447, -17.235356]
---

# Plan Director Cuenca Río Rocha – Fallas Geologicas

PDCRR (Plan Director de la Cuenca Río Rocha). Muestra la información relevante de las fallas geologicas, en el marco del Plan Director de la Cuenca Río Rocha.

## Ficha técnica

- **Capa original:** `geonode:fallas_geologicas`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_fallas_geologicas`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_fallas_geologicas)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-66.515705, -17.865453, -65.58447, -17.235356]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_fallas_geologicas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_fallas_geologicas) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_fallas_geologicas`).
[^metadata]: Metadatos de geonode:fallas_geologicas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_fallas_geologicas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_fallas_geologicas/datapackage.json`).
