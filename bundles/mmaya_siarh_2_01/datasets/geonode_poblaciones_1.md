---
type: "Dataset"
title: "Plan Director Cuenca Río Rocha – Poblaciones"
description: "PDCRR (Plan Director de la Cuenca Río Rocha). Muestra la ubicación y la información relevante de poblaciones, en el marco del Plan Director de la Cuenca Río Rocha."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_poblaciones_1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_poblaciones_1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_poblaciones_1/metadata.json"
    title: "Metadatos de geonode:poblaciones_1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_poblaciones_1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Rocha – Poblaciones"
    alt_label:
      - "geonode:poblaciones_1"
      - "geodatosbolivia_mmaya_siarh_2_geonode_poblaciones_1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_poblaciones_1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 71013
      sha256: "7a6d4cf60fc4b4e01a09e87df0abbdc28945158a87f6a16f50d3b2ba74bfde7b"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_poblaciones_1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 616490
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_poblaciones_1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 56513
      sha256: "518d998206259e2586687b7e723fdd2f5cda80094be8a3dd341a48a22b4df874"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_poblaciones_1/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_poblaciones_1/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_poblaciones_1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.490767, -17.865574, -65.593524, -17.273406]
---

# Plan Director Cuenca Río Rocha – Poblaciones

PDCRR (Plan Director de la Cuenca Río Rocha). Muestra la ubicación y la información relevante de poblaciones, en el marco del Plan Director de la Cuenca Río Rocha.

## Ficha técnica

- **Capa original:** `geonode:poblaciones_1`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_poblaciones_1`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_poblaciones_1)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 831
- **Extensión WGS84:** `[-66.490767, -17.865574, -65.593524, -17.273406]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_poblaciones_1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_poblaciones_1) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_poblaciones_1`).
[^metadata]: Metadatos de geonode:poblaciones_1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_poblaciones_1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_poblaciones_1/datapackage.json`).
