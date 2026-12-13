---
type: "Dataset"
title: "Vías Urbanas del Municipio de Camiri - PTDI"
description: "El mapa muestra vías urbanas dentro del Municipio de Camiri, según el PTDI 2021 - 2025."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_vias_urbanas_del_municipio_de_camiri_ptdi_5zr22"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_vias_urbanas_del_municipio_de_camiri_ptdi_5zr22)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vias_urbanas_del_municipio_de_camiri_ptdi_5zr22/metadata.json"
    title: "Metadatos de infospie:layer_vias_urbanas_del_municipio_de_camiri__ptdi_5zr22 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vias_urbanas_del_municipio_de_camiri_ptdi_5zr22/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Vías Urbanas del Municipio de Camiri - PTDI"
    alt_label:
      - "infospie:layer_vias_urbanas_del_municipio_de_camiri__ptdi_5zr22"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_vias_urbanas_del_municipio_de_camiri_ptdi_5zr22"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_vias_urbanas_del_municipio_de_camiri_ptdi_5zr22/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 66683
      sha256: "d71090e818fe58ed2fce009c3ca169d4c4765344ab58904fd2cd46532b75d244"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_vias_urbanas_del_municipio_de_camiri_ptdi_5zr22/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 204996
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_vias_urbanas_del_municipio_de_camiri_ptdi_5zr22/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 48045
      sha256: "505251f34385b31ba12fd248fc733f04a51c7d8616a9564ed549831a8c1b73c6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vias_urbanas_del_municipio_de_camiri_ptdi_5zr22/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vias_urbanas_del_municipio_de_camiri_ptdi_5zr22/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vias_urbanas_del_municipio_de_camiri_ptdi_5zr22/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.540931, -20.06392, -63.509751, -19.99245]
---

# Vías Urbanas del Municipio de Camiri - PTDI

El mapa muestra vías urbanas dentro del Municipio de Camiri, según el PTDI 2021 - 2025.

## Ficha técnica

- **Capa original:** `infospie:layer_vias_urbanas_del_municipio_de_camiri__ptdi_5zr22`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_vias_urbanas_del_municipio_de_camiri_ptdi_5zr22`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_vias_urbanas_del_municipio_de_camiri_ptdi_5zr22)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 52
- **Extensión WGS84:** `[-63.540931, -20.06392, -63.509751, -19.99245]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vias_urbanas_del_municipio_de_camiri_ptdi_5zr22/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_vias_urbanas_del_municipio_de_camiri_ptdi_5zr22) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_vias_urbanas_del_municipio_de_camiri_ptdi_5zr22`).
[^metadata]: Metadatos de infospie:layer_vias_urbanas_del_municipio_de_camiri__ptdi_5zr22 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vias_urbanas_del_municipio_de_camiri_ptdi_5zr22/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vias_urbanas_del_municipio_de_camiri_ptdi_5zr22/datapackage.json`).
