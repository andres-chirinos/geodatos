---
type: "Dataset"
title: "Tasa de Dependencia Económica del Municipio de Montero - PTDI"
description: "El mapa muestra la tasa de dependencia económica del municipio de Montero, este indicador mide la relación entre la población dependiente (generalmente, los jóvenes y los ancianos) y la población en edad de trabajar (habitualmente, entre 18 y 64 años), según el PTDI 2021 - 2025."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_tasa_de_dependencia_economica_del_bc02f82c1329"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_tasa_de_dependencia_economica_del_bc02f82c1329)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_tasa_de_dependencia_economica_del_municipio_de_mo_oooqr/metadata.json"
    title: "Metadatos de infospie:layer_tasa_de_dependencia_economica_del_municipio_de_mo_oooqr en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_tasa_de_dependencia_economica_del_municipio_de_mo_oooqr/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Tasa de Dependencia Económica del Municipio de Montero - PTDI"
    alt_label:
      - "infospie:layer_tasa_de_dependencia_economica_del_municipio_de_mo_oooqr"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_tasa_de_dependencia_economica_del_bc02f82c1329"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_tasa_de_dependencia_economica_del_bc02f82c1329/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 869762
      sha256: "1648b57caab15a57a64488c2290684da2c6be0f50e8b91f7050326bb98f79c70"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_tasa_de_dependencia_economica_del_bc02f82c1329/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2534432
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_tasa_de_dependencia_economica_del_bc02f82c1329/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 280672
      sha256: "890b0579cc7f5bb8d5bdbed3fc0482e498e672133cadee861d60ea6c80c2b564"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_tasa_de_dependencia_economica_del_municipio_de_mo_oooqr/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_tasa_de_dependencia_economica_del_municipio_de_mo_oooqr/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_tasa_de_dependencia_economica_del_municipio_de_mo_oooqr/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.291933, -17.391312, -63.214621, -17.29115]
---

# Tasa de Dependencia Económica del Municipio de Montero - PTDI

El mapa muestra la tasa de dependencia económica del municipio de Montero, este indicador mide la relación entre la población dependiente (generalmente, los jóvenes y los ancianos) y la población en edad de trabajar (habitualmente, entre 18 y 64 años), según el PTDI 2021 - 2025.

## Ficha técnica

- **Capa original:** `infospie:layer_tasa_de_dependencia_economica_del_municipio_de_mo_oooqr`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_tasa_de_dependencia_economica_del_bc02f82c1329`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_tasa_de_dependencia_economica_del_bc02f82c1329)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1940
- **Extensión WGS84:** `[-63.291933, -17.391312, -63.214621, -17.29115]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_tasa_de_dependencia_economica_del_municipio_de_mo_oooqr/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_tasa_de_dependencia_economica_del_bc02f82c1329) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_tasa_de_dependencia_economica_del_bc02f82c1329`).
[^metadata]: Metadatos de infospie:layer_tasa_de_dependencia_economica_del_municipio_de_mo_oooqr en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_tasa_de_dependencia_economica_del_municipio_de_mo_oooqr/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_tasa_de_dependencia_economica_del_municipio_de_mo_oooqr/datapackage.json`).
