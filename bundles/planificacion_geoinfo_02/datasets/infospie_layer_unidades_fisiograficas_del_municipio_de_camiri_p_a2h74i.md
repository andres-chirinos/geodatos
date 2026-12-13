---
type: "Dataset"
title: "Unidades Fisiográficas del Municipio de Camiri - PTDI"
description: "El mapa muestra la distribución de las unidades fisiográficas en el municipio de Camiri, en base al PTDI 2021 - 2025"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_fisiograficas_del_municip_2c733bf4ddd6"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_fisiograficas_del_municip_2c733bf4ddd6)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_fisiograficas_del_municipio_de_camiri_p_a2h74i/metadata.json"
    title: "Metadatos de infospie:layer_unidades_fisiograficas_del_municipio_de_camiri__p_a2h74i en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_fisiograficas_del_municipio_de_camiri_p_a2h74i/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Unidades Fisiográficas del Municipio de Camiri - PTDI"
    alt_label:
      - "infospie:layer_unidades_fisiograficas_del_municipio_de_camiri__p_a2h74i"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_fisiograficas_del_municip_2c733bf4ddd6"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_fisiograficas_del_municip_2c733bf4ddd6/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 80111
      sha256: "cc22ead3bc0fdc843a64f4c0d4d1a9a16f580afcb4d6b479acf04f22686b74f5"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_fisiograficas_del_municip_2c733bf4ddd6/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 303204
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_fisiograficas_del_municip_2c733bf4ddd6/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 109710
      sha256: "39086fe364abc5dbfdf10bd4274c2bbc44be69f81a9d5208cbc4251a7e4d4513"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_fisiograficas_del_municipio_de_camiri_p_a2h74i/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_fisiograficas_del_municipio_de_camiri_p_a2h74i/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_fisiograficas_del_municipio_de_camiri_p_a2h74i/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.698162, -20.241786, -63.2929, -19.860009]
---

# Unidades Fisiográficas del Municipio de Camiri - PTDI

El mapa muestra la distribución de las unidades fisiográficas en el municipio de Camiri, en base al PTDI 2021 - 2025

## Ficha técnica

- **Capa original:** `infospie:layer_unidades_fisiograficas_del_municipio_de_camiri__p_a2h74i`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_fisiograficas_del_municip_2c733bf4ddd6`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_fisiograficas_del_municip_2c733bf4ddd6)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 56
- **Extensión WGS84:** `[-63.698162, -20.241786, -63.2929, -19.860009]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_fisiograficas_del_municipio_de_camiri_p_a2h74i/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_fisiograficas_del_municip_2c733bf4ddd6) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_fisiograficas_del_municip_2c733bf4ddd6`).
[^metadata]: Metadatos de infospie:layer_unidades_fisiograficas_del_municipio_de_camiri__p_a2h74i en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_fisiograficas_del_municipio_de_camiri_p_a2h74i/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_fisiograficas_del_municipio_de_camiri_p_a2h74i/datapackage.json`).
