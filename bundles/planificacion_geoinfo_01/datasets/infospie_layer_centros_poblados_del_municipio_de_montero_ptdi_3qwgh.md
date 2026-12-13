---
type: "Dataset"
title: "Centros Poblados del Municipio de Montero - PTDI"
description: "El mapa muestra la clasificación de los centros poblados en el municipio de Montero, en base al PTDI 2021 - 2025"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_poblados_del_municipio_de_a6c88db73c88"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_poblados_del_municipio_de_a6c88db73c88)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_poblados_del_municipio_de_montero_ptdi_3qwgh/metadata.json"
    title: "Metadatos de infospie:layer_centros_poblados_del_municipio_de_montero__ptdi_3qwgh en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_poblados_del_municipio_de_montero_ptdi_3qwgh/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Centros Poblados del Municipio de Montero - PTDI"
    alt_label:
      - "infospie:layer_centros_poblados_del_municipio_de_montero__ptdi_3qwgh"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_poblados_del_municipio_de_a6c88db73c88"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_poblados_del_municipio_de_a6c88db73c88/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3973
      sha256: "9578631a1372c5021319244799382c7ddb2edfce89ad134fe4fa103f875fc2b7"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_poblados_del_municipio_de_a6c88db73c88/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2764
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_poblados_del_municipio_de_a6c88db73c88/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19121
      sha256: "8f725b242f3d53693075c55bd20d27bd0972683e116a42532dc9d55ef08f2c96"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_poblados_del_municipio_de_montero_ptdi_3qwgh/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_poblados_del_municipio_de_montero_ptdi_3qwgh/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_poblados_del_municipio_de_montero_ptdi_3qwgh/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.292007, -17.390265, -63.180282, -17.289329]
---

# Centros Poblados del Municipio de Montero - PTDI

El mapa muestra la clasificación de los centros poblados en el municipio de Montero, en base al PTDI 2021 - 2025

## Ficha técnica

- **Capa original:** `infospie:layer_centros_poblados_del_municipio_de_montero__ptdi_3qwgh`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_poblados_del_municipio_de_a6c88db73c88`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_poblados_del_municipio_de_a6c88db73c88)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-63.292007, -17.390265, -63.180282, -17.289329]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_poblados_del_municipio_de_montero_ptdi_3qwgh/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_poblados_del_municipio_de_a6c88db73c88) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_poblados_del_municipio_de_a6c88db73c88`).
[^metadata]: Metadatos de infospie:layer_centros_poblados_del_municipio_de_montero__ptdi_3qwgh en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_poblados_del_municipio_de_montero_ptdi_3qwgh/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_poblados_del_municipio_de_montero_ptdi_3qwgh/datapackage.json`).
