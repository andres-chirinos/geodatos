---
type: "Dataset"
title: "Centros de Salud en el Municipio de Camiri - PTDI"
description: "El mapa muestra los centros de salud de tipo rural y urbano en el Municipio de Camiri, según el PTDI 2021 - 2025"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_de_salud_en_el_municipio_d_6b770bd520a8"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_de_salud_en_el_municipio_d_6b770bd520a8)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_de_salud_en_el_municipio_de_camiri_ptdi_e4pkn/metadata.json"
    title: "Metadatos de infospie:layer_centros_de_salud_en_el_municipio_de_camiri__ptdi_e4pkn en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_de_salud_en_el_municipio_de_camiri_ptdi_e4pkn/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Centros de Salud en el Municipio de Camiri - PTDI"
    alt_label:
      - "infospie:layer_centros_de_salud_en_el_municipio_de_camiri__ptdi_e4pkn"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_de_salud_en_el_municipio_d_6b770bd520a8"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_de_salud_en_el_municipio_d_6b770bd520a8/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5629
      sha256: "f8dfc877315063c2bf95ecd591425a322a5733f4bb9c94ca8ae27683fb2bcdef"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_de_salud_en_el_municipio_d_6b770bd520a8/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9290
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_de_salud_en_el_municipio_d_6b770bd520a8/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23457
      sha256: "9e091ef100fb9167c951ce96d61f7546f61e3c9313494257ba54d9dcb54fef2c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_de_salud_en_el_municipio_de_camiri_ptdi_e4pkn/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_de_salud_en_el_municipio_de_camiri_ptdi_e4pkn/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_de_salud_en_el_municipio_de_camiri_ptdi_e4pkn/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.534502, -20.095549, -63.412361, -19.962589]
---

# Centros de Salud en el Municipio de Camiri - PTDI

El mapa muestra los centros de salud de tipo rural y urbano en el Municipio de Camiri, según el PTDI 2021 - 2025

## Ficha técnica

- **Capa original:** `infospie:layer_centros_de_salud_en_el_municipio_de_camiri__ptdi_e4pkn`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_de_salud_en_el_municipio_d_6b770bd520a8`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_de_salud_en_el_municipio_d_6b770bd520a8)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 19
- **Extensión WGS84:** `[-63.534502, -20.095549, -63.412361, -19.962589]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_de_salud_en_el_municipio_de_camiri_ptdi_e4pkn/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_de_salud_en_el_municipio_d_6b770bd520a8) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_de_salud_en_el_municipio_d_6b770bd520a8`).
[^metadata]: Metadatos de infospie:layer_centros_de_salud_en_el_municipio_de_camiri__ptdi_e4pkn en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_de_salud_en_el_municipio_de_camiri_ptdi_e4pkn/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_de_salud_en_el_municipio_de_camiri_ptdi_e4pkn/datapackage.json`).
