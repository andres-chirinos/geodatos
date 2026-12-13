---
type: "Dataset"
title: "Zonas de Contaminación Variada en el Municipio de Montero - PTDI"
description: "El mapa muestra la ubicación geográfica de las zonas de contaminación variada dentro del Municipio de Montero, según el PTDI 2021 - 2025."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_zonas_de_contaminacion_variada_en_8d6f1927e89f"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_zonas_de_contaminacion_variada_en_8d6f1927e89f)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_zonas_de_contaminacion_variada_en_el_municipio_de_txn7l/metadata.json"
    title: "Metadatos de infospie:layer_zonas_de_contaminacion_variada_en_el_municipio_de_txn7l en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_zonas_de_contaminacion_variada_en_el_municipio_de_txn7l/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Zonas de Contaminación Variada en el Municipio de Montero - PTDI"
    alt_label:
      - "infospie:layer_zonas_de_contaminacion_variada_en_el_municipio_de_txn7l"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_zonas_de_contaminacion_variada_en_8d6f1927e89f"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_zonas_de_contaminacion_variada_en_8d6f1927e89f/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4289
      sha256: "cac2826752cbc01aa19f08dd6b39f743a9c2bd12d0e5c9b33fdd2fffb5e83fb5"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_zonas_de_contaminacion_variada_en_8d6f1927e89f/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3634
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_zonas_de_contaminacion_variada_en_8d6f1927e89f/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18700
      sha256: "742749aba5f666c22f5573f34b20bd14f84d46fa4a85b029a6e63a4213af1b20"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_zonas_de_contaminacion_variada_en_el_municipio_de_txn7l/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_zonas_de_contaminacion_variada_en_el_municipio_de_txn7l/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_zonas_de_contaminacion_variada_en_el_municipio_de_txn7l/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.279003, -17.384094, -63.230243, -17.270108]
---

# Zonas de Contaminación Variada en el Municipio de Montero - PTDI

El mapa muestra la ubicación geográfica de las zonas de contaminación variada dentro del Municipio de Montero, según el PTDI 2021 - 2025.

## Ficha técnica

- **Capa original:** `infospie:layer_zonas_de_contaminacion_variada_en_el_municipio_de_txn7l`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_zonas_de_contaminacion_variada_en_8d6f1927e89f`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_zonas_de_contaminacion_variada_en_8d6f1927e89f)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-63.279003, -17.384094, -63.230243, -17.270108]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_zonas_de_contaminacion_variada_en_el_municipio_de_txn7l/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_zonas_de_contaminacion_variada_en_8d6f1927e89f) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_zonas_de_contaminacion_variada_en_8d6f1927e89f`).
[^metadata]: Metadatos de infospie:layer_zonas_de_contaminacion_variada_en_el_municipio_de_txn7l en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_zonas_de_contaminacion_variada_en_el_municipio_de_txn7l/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_zonas_de_contaminacion_variada_en_el_municipio_de_txn7l/datapackage.json`).
