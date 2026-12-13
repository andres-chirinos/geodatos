---
type: "Dataset"
title: "Plan Director Cuenca Río Guadalquivir - Poblaciones CNPV 2012"
description: "PDCRGu (Plan Director de la Cuenca Río Guadalquivir). Muestra la ubicacion e información del las ploblaciones segun censo nacional de poblacion y vivienda 2012, en el marco del Plan Director de la Cuenca del Río Guadalquivir."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_poblacion_comdad_2012"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_poblacion_comdad_2012)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_poblacion_comdad_2012/metadata.json"
    title: "Metadatos de geonode:poblacion_comdad_2012 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_poblacion_comdad_2012/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Guadalquivir - Poblaciones CNPV 2012"
    alt_label:
      - "geonode:poblacion_comdad_2012"
      - "geodatosbolivia_mmaya_siarh_2_geonode_poblacion_comdad_2012"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_poblacion_comdad_2012/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 13067
      sha256: "9bafee3c688302862b3696fddb30199476cf6cce61e1319edb6cfd44b22c98fa"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_poblacion_comdad_2012/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 61398
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_poblacion_comdad_2012/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 39709
      sha256: "c61255f0a2d3ab64908b0b074265336d7c9e0a6d0918bdb65e714559c40b28bd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_poblacion_comdad_2012/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_poblacion_comdad_2012/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_poblacion_comdad_2012/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.984261, -22.00111, -64.433248, -21.218056]
---

# Plan Director Cuenca Río Guadalquivir - Poblaciones CNPV 2012

PDCRGu (Plan Director de la Cuenca Río Guadalquivir). Muestra la ubicacion e información del las ploblaciones segun censo nacional de poblacion y vivienda 2012, en el marco del Plan Director de la Cuenca del Río Guadalquivir.

## Ficha técnica

- **Capa original:** `geonode:poblacion_comdad_2012`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_poblacion_comdad_2012`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_poblacion_comdad_2012)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 160
- **Extensión WGS84:** `[-64.984261, -22.00111, -64.433248, -21.218056]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_poblacion_comdad_2012/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_poblacion_comdad_2012) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_poblacion_comdad_2012`).
[^metadata]: Metadatos de geonode:poblacion_comdad_2012 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_poblacion_comdad_2012/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_poblacion_comdad_2012/datapackage.json`).
