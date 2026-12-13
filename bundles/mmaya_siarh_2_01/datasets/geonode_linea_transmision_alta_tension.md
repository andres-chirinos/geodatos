---
type: "Dataset"
title: "Plan Director Cuenca Río Guadalquivir – Linea de Transmisión Alta Tensión"
description: "PDCRGu (Plan Director de la Cuenca Río Guadalquivir). Muestra la georreferenciación e información de lineas de Transmisión de Alta Tensión en el área del Plan Director de la Cuenca del Río Guadalquivir."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_linea_transmision_alta_tension"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_linea_transmision_alta_tension)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_linea_transmision_alta_tension/metadata.json"
    title: "Metadatos de geonode:linea_transmision_alta_tension en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_linea_transmision_alta_tension/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Guadalquivir – Linea de Transmisión Alta Tensión"
    alt_label:
      - "geonode:linea_transmision_alta_tension"
      - "geodatosbolivia_mmaya_siarh_2_geonode_linea_transmision_alta_tension"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_linea_transmision_alta_tension/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5534
      sha256: "ef2bad4f619606479c774b648b1f64139f5b891f2c541648c737dfc283bfac69"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_linea_transmision_alta_tension/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4413
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_linea_transmision_alta_tension/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25356
      sha256: "2e720bcea68f5dfb1501d010e05fad6f8a564ad8d5e52ee35e0b580c6dc9451f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_linea_transmision_alta_tension/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_linea_transmision_alta_tension/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_linea_transmision_alta_tension/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.922903, -21.487889, -64.420294, -21.384486]
---

# Plan Director Cuenca Río Guadalquivir – Linea de Transmisión Alta Tensión

PDCRGu (Plan Director de la Cuenca Río Guadalquivir). Muestra la georreferenciación e información de lineas de  Transmisión de Alta Tensión en el área del  Plan Director de la Cuenca del Río Guadalquivir.

## Ficha técnica

- **Capa original:** `geonode:linea_transmision_alta_tension`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_linea_transmision_alta_tension`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_linea_transmision_alta_tension)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-64.922903, -21.487889, -64.420294, -21.384486]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_linea_transmision_alta_tension/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_linea_transmision_alta_tension) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_linea_transmision_alta_tension`).
[^metadata]: Metadatos de geonode:linea_transmision_alta_tension en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_linea_transmision_alta_tension/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_linea_transmision_alta_tension/datapackage.json`).
