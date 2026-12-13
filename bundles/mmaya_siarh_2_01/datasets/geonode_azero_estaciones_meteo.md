---
type: "Dataset"
title: "Plan Director Cuenca Río Azero - Estaciones Meteorológicas"
description: "PDCRA (Plan Director de la Cuenca Rio Azero). Muestra las estaciones Meteorológicas consideradas en el estudio hidrológico, balance hídrico y Gestión de Agua realizado en el marco del Estudio: Diagnóstico Integral y formulación de la propuesta de lineamientos estratégicos e institucionales para el…"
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_estaciones_meteo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_azero_estaciones_meteo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_estaciones_meteo/metadata.json"
    title: "Metadatos de geonode:azero_estaciones_meteo en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_estaciones_meteo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Azero - Estaciones Meteorológicas"
    alt_label:
      - "geonode:azero_estaciones_meteo"
      - "geodatosbolivia_mmaya_siarh_2_geonode_azero_estaciones_meteo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_estaciones_meteo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4760
      sha256: "00fbd8b9f7e881c8b510fe14fa2501112b107a917865125cf0ceb6bc5a2eba93"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_estaciones_meteo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9146
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_estaciones_meteo/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24187
      sha256: "c370392c1adce91fc777f22d586c515670ea5162322982b17b290d590cd84768"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_estaciones_meteo/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_estaciones_meteo/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_estaciones_meteo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.1333, -20.3636, -63.5258, -18.8278]
---

# Plan Director Cuenca Río Azero - Estaciones Meteorológicas

PDCRA (Plan Director de la Cuenca Rio Azero).  Muestra las estaciones Meteorológicas consideradas en el estudio hidrológico, balance hídrico y Gestión de Agua realizado en el marco del Estudio: Diagnóstico Integral y formulación de la propuesta de lineamientos estratégicos e institucionales para el Plan Director de la Cuenca Azero.

## Ficha técnica

- **Capa original:** `geonode:azero_estaciones_meteo`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_azero_estaciones_meteo`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_estaciones_meteo)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 32
- **Extensión WGS84:** `[-65.1333, -20.3636, -63.5258, -18.8278]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_estaciones_meteo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_azero_estaciones_meteo) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_estaciones_meteo`).
[^metadata]: Metadatos de geonode:azero_estaciones_meteo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_estaciones_meteo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_estaciones_meteo/datapackage.json`).
