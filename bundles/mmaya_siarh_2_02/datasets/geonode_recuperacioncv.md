---
type: "Dataset"
title: "Plan Director Cuenca Río Mizque - Recuperación Cobertura Vegetal"
description: "PDCRM (Plan Director de la Cuenca Río Mizque). Muestra la información relevante de la recuperacion cobertura vegetal, en el marco del Plan Director de la Cuenca Río Mizque."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_recuperacioncv"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_recuperacioncv)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_recuperacioncv/metadata.json"
    title: "Metadatos de geonode:recuperacioncv en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_recuperacioncv/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Mizque - Recuperación Cobertura Vegetal"
    alt_label:
      - "geonode:recuperacioncv"
      - "geodatosbolivia_mmaya_siarh_2_geonode_recuperacioncv"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_recuperacioncv/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2099696
      sha256: "c401803ddf06c124ef76e11278da3a217dbdf4df7ed0514afb8830840f50e2ae"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_recuperacioncv/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5995206
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_recuperacioncv/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 580791
      sha256: "98254ad5f2f2c832969cdbed4f19938a307192dcb2913ee2cf02a815821d466b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_recuperacioncv/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_recuperacioncv/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_recuperacioncv/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.763866, -18.732395, -64.112418, -17.511028]
---

# Plan Director Cuenca Río Mizque - Recuperación Cobertura Vegetal

PDCRM (Plan Director de la Cuenca Río Mizque).  Muestra la información relevante de la recuperacion cobertura vegetal, en el marco del Plan Director de la Cuenca Río Mizque.

## Ficha técnica

- **Capa original:** `geonode:recuperacioncv`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_recuperacioncv`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_recuperacioncv)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 12773
- **Extensión WGS84:** `[-65.763866, -18.732395, -64.112418, -17.511028]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_recuperacioncv/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_recuperacioncv) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_recuperacioncv`).
[^metadata]: Metadatos de geonode:recuperacioncv en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_recuperacioncv/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_recuperacioncv/datapackage.json`).
