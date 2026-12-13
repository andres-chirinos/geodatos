---
type: "Dataset"
title: "Vegetación del Municipio de Montero - PTDI"
description: "El mapa describe la cobertura de vegetación y áreas antrópicas en el municipio de Montero, según el PTDI 2021 - 2025."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_vegetacion_del_municipio_de_montero_ptdi_mkk7z"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_vegetacion_del_municipio_de_montero_ptdi_mkk7z)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vegetacion_del_municipio_de_montero_ptdi_mkk7z/metadata.json"
    title: "Metadatos de infospie:layer_vegetacion_del_municipio_de_montero__ptdi_mkk7z en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vegetacion_del_municipio_de_montero_ptdi_mkk7z/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Vegetación del Municipio de Montero - PTDI"
    alt_label:
      - "infospie:layer_vegetacion_del_municipio_de_montero__ptdi_mkk7z"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_vegetacion_del_municipio_de_montero_ptdi_mkk7z"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_vegetacion_del_municipio_de_montero_ptdi_mkk7z/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 15657
      sha256: "a98fe3f52605981474bda3ee6cc72400f540c38fb6d06b6d426b84ed90bb5cc3"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_vegetacion_del_municipio_de_montero_ptdi_mkk7z/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 37659
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_vegetacion_del_municipio_de_montero_ptdi_mkk7z/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 70242
      sha256: "cced6b417eb905c24739ea1645393421d98b32c571f7b0ae6da7eb76813b009d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vegetacion_del_municipio_de_montero_ptdi_mkk7z/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vegetacion_del_municipio_de_montero_ptdi_mkk7z/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vegetacion_del_municipio_de_montero_ptdi_mkk7z/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.335633, -17.426975, -63.128178, -17.254645]
---

# Vegetación del Municipio de Montero - PTDI

El mapa describe la cobertura de vegetación y áreas antrópicas en el municipio de Montero, según el PTDI 2021 - 2025.

## Ficha técnica

- **Capa original:** `infospie:layer_vegetacion_del_municipio_de_montero__ptdi_mkk7z`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_vegetacion_del_municipio_de_montero_ptdi_mkk7z`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_vegetacion_del_municipio_de_montero_ptdi_mkk7z)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 18
- **Extensión WGS84:** `[-63.335633, -17.426975, -63.128178, -17.254645]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vegetacion_del_municipio_de_montero_ptdi_mkk7z/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_vegetacion_del_municipio_de_montero_ptdi_mkk7z) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_vegetacion_del_municipio_de_montero_ptdi_mkk7z`).
[^metadata]: Metadatos de infospie:layer_vegetacion_del_municipio_de_montero__ptdi_mkk7z en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vegetacion_del_municipio_de_montero_ptdi_mkk7z/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vegetacion_del_municipio_de_montero_ptdi_mkk7z/datapackage.json`).
