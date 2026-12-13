---
type: "Dataset"
title: "Plan Director Cuenca Río Azero - Potencial Productivo"
description: "PDCRA (Plan Director de la Cuenca Río Azero). Muestra la información geográfica sobre el potencial productivo en sus diferentes rubros, procesados a través de la Unidad de Análisis Productivo (UDAPRO) y plasmados en el Sistema de Información Territorial de Apoyo a la Producción (SITAP)"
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_potencial_productivo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_azero_potencial_productivo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_potencial_productivo/metadata.json"
    title: "Metadatos de geonode:azero_potencial_productivo en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_potencial_productivo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Azero - Potencial Productivo"
    alt_label:
      - "geonode:azero_potencial_productivo"
      - "geodatosbolivia_mmaya_siarh_2_geonode_azero_potencial_productivo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_potencial_productivo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3007563
      sha256: "6b5b167b537a7638f9b08193345dcd857ff5b16ab5aef691a5d8ed78589c78b0"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_potencial_productivo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10682788
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_potencial_productivo/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1172434
      sha256: "7352f74b1ffde98d24312df9cd2616fdb0a9c56f3bfd70e6a57c0cd840000f00"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_potencial_productivo/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_potencial_productivo/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_potencial_productivo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.691553, -20.100523, -63.90022, -18.977193]
---

# Plan Director Cuenca Río Azero - Potencial Productivo

PDCRA (Plan Director de la Cuenca Río Azero). Muestra la información geográfica sobre el potencial productivo en sus diferentes rubros, procesados a través de la Unidad de Análisis Productivo (UDAPRO) y plasmados en el Sistema de Información Territorial de Apoyo a la Producción (SITAP)

## Ficha técnica

- **Capa original:** `geonode:azero_potencial_productivo`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_azero_potencial_productivo`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_potencial_productivo)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 65
- **Extensión WGS84:** `[-64.691553, -20.100523, -63.90022, -18.977193]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_potencial_productivo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_azero_potencial_productivo) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_potencial_productivo`).
[^metadata]: Metadatos de geonode:azero_potencial_productivo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_potencial_productivo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_potencial_productivo/datapackage.json`).
