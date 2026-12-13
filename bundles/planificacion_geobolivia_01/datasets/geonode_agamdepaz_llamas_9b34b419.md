---
type: "Dataset"
title: "Población Ganadera de Llamas en el Departamento de La Paz"
description: "La producción de la ganadería camélida (llamas) en el departamento está distribuida en las zonas que comprenden los Valles Cerrados, el Altiplano Norte y altiplano Central. Se identifica el área principal con potencial productivo de ganadería camélida (llamas) en el Altiplano Central, extendiéndose…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_agamdepaz_llamas_9b34b419"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_agamdepaz_llamas_9b34b419)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_agamdepaz_llamas_9b34b419/metadata.json"
    title: "Metadatos de geonode:agamdepaz_llamas_9b34b419 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_agamdepaz_llamas_9b34b419/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Población Ganadera de Llamas en el Departamento de La Paz"
    alt_label:
      - "geonode:agamdepaz_llamas_9b34b419"
      - "geodatosbolivia_planificacion_geobolivia_geonode_agamdepaz_llamas_9b34b419"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_agamdepaz_llamas_9b34b419/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1003183
      sha256: "1a98af129b90ecc70aea7988deba9ae019ea21f879676e1eed680f65eacbb46e"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_agamdepaz_llamas_9b34b419/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2577406
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_agamdepaz_llamas_9b34b419/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 206330
      sha256: "5b0ab3b5d457db3db533571954cc3ac677aac48808836d53be84356b3ae5957d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_agamdepaz_llamas_9b34b419/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_agamdepaz_llamas_9b34b419/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_agamdepaz_llamas_9b34b419/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -18.046856, -66.732113, -14.497991]
---

# Población Ganadera de Llamas en el Departamento de La Paz

La producción de la ganadería camélida (llamas) en el departamento está distribuida en las zonas que comprenden los Valles Cerrados, el Altiplano Norte y altiplano Central. Se identifica el área principal con potencial productivo de ganadería camélida (llamas) en el Altiplano Central, extendiéndose desde el centro hacia el oeste.

## Ficha técnica

- **Capa original:** `geonode:agamdepaz_llamas_9b34b419`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_agamdepaz_llamas_9b34b419`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_agamdepaz_llamas_9b34b419)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 71
- **Extensión WGS84:** `[-69.645246, -18.046856, -66.732113, -14.497991]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_agamdepaz_llamas_9b34b419/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_agamdepaz_llamas_9b34b419) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_agamdepaz_llamas_9b34b419`).
[^metadata]: Metadatos de geonode:agamdepaz_llamas_9b34b419 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_agamdepaz_llamas_9b34b419/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_agamdepaz_llamas_9b34b419/datapackage.json`).
