---
type: "Dataset"
title: "Estaciones de Peaje en el Territorio Nacional"
description: "El mapa presenta la distribución de las estaciones de peaje a nivel nacional, según la información proporcionada por la unidad de Peaje de la dirección de operaciones de Vías Bolivia."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_de_peaje_en_el_territor_65609009d84f"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_de_peaje_en_el_territor_65609009d84f)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estaciones_de_peaje_en_el_territorio_nacional_zad0e/metadata.json"
    title: "Metadatos de infospie:layer_estaciones_de_peaje_en_el_territorio_nacional_zad0e en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estaciones_de_peaje_en_el_territorio_nacional_zad0e/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Estaciones de Peaje en el Territorio Nacional"
    alt_label:
      - "infospie:layer_estaciones_de_peaje_en_el_territorio_nacional_zad0e"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_de_peaje_en_el_territor_65609009d84f"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_de_peaje_en_el_territor_65609009d84f/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 17563
      sha256: "1716baa008948d264d6c06669dabb575b04c8b078529195eca44f8075412dc7f"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_de_peaje_en_el_territor_65609009d84f/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 67080
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_de_peaje_en_el_territor_65609009d84f/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 27775
      sha256: "73566e99d6d07653b4165e483e902b1281a8b605072a25bcb9bf39925ea92826"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estaciones_de_peaje_en_el_territorio_nacional_zad0e/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estaciones_de_peaje_en_el_territorio_nacional_zad0e/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estaciones_de_peaje_en_el_territorio_nacional_zad0e/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.005269, -22.726278, -57.880522, -10.865361]
---

# Estaciones de Peaje en el Territorio Nacional

El mapa presenta la distribución de las estaciones de peaje a nivel nacional, según la información proporcionada por la unidad de Peaje de la dirección de operaciones de Vías Bolivia.

## Ficha técnica

- **Capa original:** `infospie:layer_estaciones_de_peaje_en_el_territorio_nacional_zad0e`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_de_peaje_en_el_territor_65609009d84f`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_de_peaje_en_el_territor_65609009d84f)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 159
- **Extensión WGS84:** `[-69.005269, -22.726278, -57.880522, -10.865361]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estaciones_de_peaje_en_el_territorio_nacional_zad0e/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_de_peaje_en_el_territor_65609009d84f) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_estaciones_de_peaje_en_el_territor_65609009d84f`).
[^metadata]: Metadatos de infospie:layer_estaciones_de_peaje_en_el_territorio_nacional_zad0e en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estaciones_de_peaje_en_el_territorio_nacional_zad0e/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_estaciones_de_peaje_en_el_territorio_nacional_zad0e/datapackage.json`).
