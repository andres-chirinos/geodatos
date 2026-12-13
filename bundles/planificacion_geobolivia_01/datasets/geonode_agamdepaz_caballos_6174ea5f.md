---
type: "Dataset"
title: "Población Ganadera de Caballos en el Departamento de La Paz"
description: "La población de caballos en el departamento de La Paz está distribuida en todas las zonas agroproductivas. Se identifican 2 áreas con potencial, el área principal se ubica entre los municipios de la zona de la Amazonia y la zona de los Yungas del Norte (norte). Existe un área potencial que se ubica…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_agamdepaz_caballos_6174ea5f"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_agamdepaz_caballos_6174ea5f)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_agamdepaz_caballos_6174ea5f/metadata.json"
    title: "Metadatos de geonode:agamdepaz_caballos_6174ea5f en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_agamdepaz_caballos_6174ea5f/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Población Ganadera de Caballos en el Departamento de La Paz"
    alt_label:
      - "geonode:agamdepaz_caballos_6174ea5f"
      - "geodatosbolivia_planificacion_geobolivia_geonode_agamdepaz_caballos_6174ea5f"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_agamdepaz_caballos_6174ea5f/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1249147
      sha256: "11a291b8c18446d955456dca34c316680953525ebca5da347004cc719aee7ee1"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_agamdepaz_caballos_6174ea5f/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3487811
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_agamdepaz_caballos_6174ea5f/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 189600
      sha256: "62615634dd5487944cd9c0a9fd85c957bbe9e4184e00e20c8a236ec2698cce0a"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_agamdepaz_caballos_6174ea5f/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_agamdepaz_caballos_6174ea5f/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_agamdepaz_caballos_6174ea5f/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.364394, -18.046856, -66.732113, -11.849681]
---

# Población Ganadera de Caballos en el Departamento de La Paz

La población de caballos en el departamento de La Paz está distribuida en todas las zonas agroproductivas. Se identifican 2 áreas con potencial, el área principal se ubica entre los municipios de la zona de la Amazonia y la zona de los Yungas del Norte (norte). Existe un área potencial que se ubica en la zona de los Valles Cerrados y municipios colindantes tanto de la zona de los Yungas del Norte como municipios de la zona del Altiplano Norte.

## Ficha técnica

- **Capa original:** `geonode:agamdepaz_caballos_6174ea5f`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_agamdepaz_caballos_6174ea5f`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_agamdepaz_caballos_6174ea5f)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 71
- **Extensión WGS84:** `[-69.364394, -18.046856, -66.732113, -11.849681]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_agamdepaz_caballos_6174ea5f/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_agamdepaz_caballos_6174ea5f) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_agamdepaz_caballos_6174ea5f`).
[^metadata]: Metadatos de geonode:agamdepaz_caballos_6174ea5f en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_agamdepaz_caballos_6174ea5f/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_agamdepaz_caballos_6174ea5f/datapackage.json`).
