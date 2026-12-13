---
type: "Dataset"
title: "Unidades Fisiográficas del Municipio de Montero - PTDI"
description: "El mapa muestra la clasificación de las unidades fisiográficas dentro del municipio de Montero, las cuales agrupan áreas con características geográficas similares, como montañas, valles o llanuras, son fundamentales para entender el uso del suelo, el manejo de los recursos naturales y la planificac…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geoinfo"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_fisiograficas_del_municip_440141ad3c52"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_fisiograficas_del_municip_440141ad3c52)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_fisiograficas_del_municipio_de_montero_fo4s9/metadata.json"
    title: "Metadatos de infospie:layer_unidades_fisiograficas_del_municipio_de_montero___fo4s9 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_fisiograficas_del_municipio_de_montero_fo4s9/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Unidades Fisiográficas del Municipio de Montero - PTDI"
    alt_label:
      - "infospie:layer_unidades_fisiograficas_del_municipio_de_montero___fo4s9"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_fisiograficas_del_municip_440141ad3c52"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_fisiograficas_del_municip_440141ad3c52/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 66220
      sha256: "872a67d91e5ebea2dc71cb07ffd389e036eb5cd61b77a730d8984185d570e1e9"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_fisiograficas_del_municip_440141ad3c52/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 256252
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_fisiograficas_del_municip_440141ad3c52/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 101586
      sha256: "a59e1094ce24419c147b949415ecdedeba928b3fa234913761483b4c2d9183d9"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geoinfo.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_fisiograficas_del_municipio_de_montero_fo4s9/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_fisiograficas_del_municipio_de_montero_fo4s9/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_fisiograficas_del_municipio_de_montero_fo4s9/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.335633, -17.426975, -63.128178, -17.254645]
---

# Unidades Fisiográficas del Municipio de Montero - PTDI

El mapa muestra la clasificación de las unidades fisiográficas dentro del municipio de Montero, las cuales agrupan áreas con características geográficas similares, como montañas, valles o llanuras, son fundamentales para entender el uso del suelo, el manejo de los recursos naturales y la planificación territorial, según el PTDI 2021-2025.

## Ficha técnica

- **Capa original:** `infospie:layer_unidades_fisiograficas_del_municipio_de_montero___fo4s9`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_fisiograficas_del_municip_440141ad3c52`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_fisiograficas_del_municip_440141ad3c52)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 35
- **Extensión WGS84:** `[-63.335633, -17.426975, -63.128178, -17.254645]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_fisiograficas_del_municipio_de_montero_fo4s9/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_fisiograficas_del_municip_440141ad3c52) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_fisiograficas_del_municip_440141ad3c52`).
[^metadata]: Metadatos de infospie:layer_unidades_fisiograficas_del_municipio_de_montero___fo4s9 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_fisiograficas_del_municipio_de_montero_fo4s9/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_fisiograficas_del_municipio_de_montero_fo4s9/datapackage.json`).
