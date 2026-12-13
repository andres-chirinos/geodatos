---
type: "Dataset"
title: "Plan Director Cuenca Río Azero - Escurrimiento Superficial por Subcuencas"
description: "PDCRA (Plan Director de la Cuenca Río Azero). Muestra información relevante del escurrimiento superficial por subcuenca obtenidas del estudio hidrológico, balance hídrico y Gestión de Agua realizado del Diagnóstico Integral y formulación de la propuesta de lineamientos estratégicos e institucionale…"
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_subcuencasescurrimientos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_azero_subcuencasescurrimientos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_subcuencasescurrimientos/metadata.json"
    title: "Metadatos de geonode:azero_subcuencasescurrimientos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_subcuencasescurrimientos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Azero - Escurrimiento Superficial por Subcuencas"
    alt_label:
      - "geonode:azero_subcuencasescurrimientos"
      - "geodatosbolivia_mmaya_siarh_2_geonode_azero_subcuencasescurrimientos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_subcuencasescurrimientos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 209740
      sha256: "f00466419658a15c74259cc7ae92ac44144479799383f8614b81d1c139856dd2"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_subcuencasescurrimientos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 529179
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_subcuencasescurrimientos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 78122
      sha256: "9173a99f778357911886c82e656abdf635036ac0bdfc8dab07c03eadc5b5287d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_subcuencasescurrimientos/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_subcuencasescurrimientos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_subcuencasescurrimientos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.691553, -20.100523, -63.90022, -18.977193]
---

# Plan Director Cuenca Río Azero - Escurrimiento Superficial por Subcuencas

PDCRA (Plan Director de la Cuenca Río Azero). Muestra información relevante del escurrimiento superficial por subcuenca obtenidas del estudio hidrológico, balance hídrico y Gestión de Agua realizado del Diagnóstico Integral y formulación de la propuesta de lineamientos estratégicos e institucionales para el Plan Director de la Cuenca Azero.

## Ficha técnica

- **Capa original:** `geonode:azero_subcuencasescurrimientos`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_azero_subcuencasescurrimientos`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_subcuencasescurrimientos)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-64.691553, -20.100523, -63.90022, -18.977193]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_subcuencasescurrimientos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_azero_subcuencasescurrimientos) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_subcuencasescurrimientos`).
[^metadata]: Metadatos de geonode:azero_subcuencasescurrimientos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_subcuencasescurrimientos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_subcuencasescurrimientos/datapackage.json`).
