---
type: "Dataset"
title: "Riesgo de Deforestación (Cuenca del Río Coroico)"
description: "El mapa muestra el riesgo de deforestación en la cuenca Coroico, clasificado en cinco niveles, permite identificar las zonas más vulnerables a la pérdida de cobertura boscosa. Esta información contribuye al análisis y gestión ambiental del territorio, para la propuesta de zonificación agroecológica…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_deforestacion_cuenca_del_899274777a97"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_deforestacion_cuenca_del_899274777a97)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_deforestacion_cuenca_del_rio_coroico_sh5g9i/metadata.json"
    title: "Metadatos de infospie:layer_riesgo_de_deforestacion_cuenca_del_rio_coroico_sh5g9i en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_deforestacion_cuenca_del_rio_coroico_sh5g9i/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Riesgo de Deforestación (Cuenca del Río Coroico)"
    alt_label:
      - "infospie:layer_riesgo_de_deforestacion_cuenca_del_rio_coroico_sh5g9i"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_deforestacion_cuenca_del_899274777a97"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_deforestacion_cuenca_del_899274777a97/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5928580
      sha256: "fad7d4363ab42f3ffebe8bb02d5f696512d7c2ab11759d7af70bf91a7d9924d7"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_deforestacion_cuenca_del_899274777a97/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 20874422
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_deforestacion_cuenca_del_899274777a97/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 677242
      sha256: "388c13fec8e39176dbdac81ce8606a49ae103b3482cc147eda62d856250da741"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_deforestacion_cuenca_del_rio_coroico_sh5g9i/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_deforestacion_cuenca_del_rio_coroico_sh5g9i/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_deforestacion_cuenca_del_rio_coroico_sh5g9i/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.538229, -16.413134, -67.227433, -15.102938]
---

# Riesgo de Deforestación (Cuenca del Río Coroico)

El mapa muestra el riesgo de deforestación en la cuenca Coroico, clasificado en cinco niveles, permite identificar las zonas más vulnerables a la pérdida de cobertura boscosa. Esta información contribuye al análisis y gestión ambiental del territorio, para la propuesta de zonificación agroecológica de la cuenca.

## Ficha técnica

- **Capa original:** `infospie:layer_riesgo_de_deforestacion_cuenca_del_rio_coroico_sh5g9i`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_deforestacion_cuenca_del_899274777a97`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_deforestacion_cuenca_del_899274777a97)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 952
- **Extensión WGS84:** `[-68.538229, -16.413134, -67.227433, -15.102938]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_deforestacion_cuenca_del_rio_coroico_sh5g9i/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_deforestacion_cuenca_del_899274777a97) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_deforestacion_cuenca_del_899274777a97`).
[^metadata]: Metadatos de infospie:layer_riesgo_de_deforestacion_cuenca_del_rio_coroico_sh5g9i en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_deforestacion_cuenca_del_rio_coroico_sh5g9i/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_deforestacion_cuenca_del_rio_coroico_sh5g9i/datapackage.json`).
