---
type: "Dataset"
title: "Plan Director Cuenca Río Yapacaní - Uso Actual del Suelo"
description: "PDCRY (Plan Director de la Cuenca Río Yapacaní). Muestra la información relevante de la cobertura y uso actual del suelo en el marco del Plan Director de la Cuenca del Río Yapacaní."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cobertura_uso_actual"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_cobertura_uso_actual)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cobertura_uso_actual/metadata.json"
    title: "Metadatos de geonode:cobertura_uso_actual en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cobertura_uso_actual/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Yapacaní - Uso Actual del Suelo"
    alt_label:
      - "geonode:cobertura_uso_actual"
      - "geodatosbolivia_mmaya_siarh_2_geonode_cobertura_uso_actual"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cobertura_uso_actual/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 54603867
      sha256: "423fcbb32e0207d5c5e7207b07b1c1e357602b20e4ca40ca310d1e5fdc07f2f2"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cobertura_uso_actual/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 123761065
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cobertura_uso_actual/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 14463730
      sha256: "7c68400647792a2c236c6c315b3d483fc6c901c73978c65409bbb8be3b970255"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cobertura_uso_actual/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cobertura_uso_actual/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cobertura_uso_actual/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.488274, -18.554223, -63.466015, -15.969997]
---

# Plan Director Cuenca Río Yapacaní - Uso Actual del Suelo

PDCRY (Plan Director de la Cuenca Río Yapacaní). Muestra la información relevante de la cobertura y uso actual del suelo en el marco del Plan Director de la Cuenca del Río Yapacaní.

## Ficha técnica

- **Capa original:** `geonode:cobertura_uso_actual`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_cobertura_uso_actual`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cobertura_uso_actual)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 13
- **Extensión WGS84:** `[-64.488274, -18.554223, -63.466015, -15.969997]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cobertura_uso_actual/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_cobertura_uso_actual) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cobertura_uso_actual`).
[^metadata]: Metadatos de geonode:cobertura_uso_actual en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cobertura_uso_actual/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cobertura_uso_actual/datapackage.json`).
