---
type: "Dataset"
title: "Plan Director Cuenca Río Azero - Inventario de Presas 2011"
description: "PDCRA (Plan Director de la Cuenca Río Azero). Muestra la ubicación de Presas a una escala 1: 250.000, en el marco del Plan Director de la Cuenca del Río Azero."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_inventario_presas_2011"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_azero_inventario_presas_2011)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_inventario_presas_2011/metadata.json"
    title: "Metadatos de geonode:azero_inventario_presas_2011 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_inventario_presas_2011/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Azero - Inventario de Presas 2011"
    alt_label:
      - "geonode:azero_inventario_presas_2011"
      - "geodatosbolivia_mmaya_siarh_2_geonode_azero_inventario_presas_2011"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_inventario_presas_2011/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3514
      sha256: "6996fbf094ddb86f060b1a5b6a7af1dfbe369da7154732a3fa0cc79fda44acfb"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_inventario_presas_2011/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 656
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_inventario_presas_2011/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 16685
      sha256: "b269af16aada753daba35f5366ddd5a0117567685c9d652a33cb77235ac048cf"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_inventario_presas_2011/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_inventario_presas_2011/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_inventario_presas_2011/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.3961, -19.6233, -64.3961, -19.6233]
---

# Plan Director Cuenca Río Azero - Inventario de Presas 2011

PDCRA (Plan Director de la Cuenca Río Azero). Muestra la ubicación de Presas a una escala 1: 250.000, en el marco del Plan Director de la Cuenca del Río Azero.

## Ficha técnica

- **Capa original:** `geonode:azero_inventario_presas_2011`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_azero_inventario_presas_2011`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_inventario_presas_2011)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-64.3961, -19.6233, -64.3961, -19.6233]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_inventario_presas_2011/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_azero_inventario_presas_2011) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_inventario_presas_2011`).
[^metadata]: Metadatos de geonode:azero_inventario_presas_2011 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_inventario_presas_2011/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_inventario_presas_2011/datapackage.json`).
