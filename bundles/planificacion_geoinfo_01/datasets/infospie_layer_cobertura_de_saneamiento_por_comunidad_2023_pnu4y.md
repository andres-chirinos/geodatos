---
type: "Dataset"
title: "Cobertura de saneamiento por comunidad (2023)"
description: "El mapa de cobertura de saneamiento a nivel de comunidad al mes de noviembre de 2023, presenta la proporción de población que cuenta con servicio de saneamiento. En área urbana, es aquella que tiene conexión a la red de alcantarillado o cuenta con un baño ecológico. En área rural, es aquella que ac…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_saneamiento_por_comun_a55bb3d05fec"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_saneamiento_por_comun_a55bb3d05fec)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_saneamiento_por_comunidad_2023_pnu4y/metadata.json"
    title: "Metadatos de infospie:layer_cobertura_de_saneamiento_por_comunidad_2023_pnu4y en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_saneamiento_por_comunidad_2023_pnu4y/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cobertura de saneamiento por comunidad (2023)"
    alt_label:
      - "infospie:layer_cobertura_de_saneamiento_por_comunidad_2023_pnu4y"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_saneamiento_por_comun_a55bb3d05fec"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_saneamiento_por_comun_a55bb3d05fec/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1024651
      sha256: "d7154dbb797296164727e88cf64e601a5b90e45240904483283973585697d4e9"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_saneamiento_por_comun_a55bb3d05fec/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7177370
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_saneamiento_por_comun_a55bb3d05fec/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 494281
      sha256: "01298dfcf48da120dfd03b2bcb5a9165f2ff533e873b6963dea83f6e26c9800d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_saneamiento_por_comunidad_2023_pnu4y/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_saneamiento_por_comunidad_2023_pnu4y/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_saneamiento_por_comunidad_2023_pnu4y/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.555676, -22.851619, -57.564322, -9.834184]
---

# Cobertura de saneamiento por comunidad (2023)

El mapa de cobertura de saneamiento a nivel de comunidad al mes de noviembre de 2023, presenta la proporción de población que cuenta con servicio de saneamiento. En área urbana, es aquella que tiene conexión a la red de alcantarillado o cuenta con un baño ecológico. En área rural, es aquella que accede al servicio mediante conexión a la red de alcantarillado, baño ecológico, conexión a cámara séptica, letrina con descarga a pozo de absorción o letrina de pozo con loza (tapa).

## Ficha técnica

- **Capa original:** `infospie:layer_cobertura_de_saneamiento_por_comunidad_2023_pnu4y`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_saneamiento_por_comun_a55bb3d05fec`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_saneamiento_por_comun_a55bb3d05fec)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 19419
- **Extensión WGS84:** `[-69.555676, -22.851619, -57.564322, -9.834184]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_saneamiento_por_comunidad_2023_pnu4y/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_saneamiento_por_comun_a55bb3d05fec) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_saneamiento_por_comun_a55bb3d05fec`).
[^metadata]: Metadatos de infospie:layer_cobertura_de_saneamiento_por_comunidad_2023_pnu4y en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_saneamiento_por_comunidad_2023_pnu4y/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_saneamiento_por_comunidad_2023_pnu4y/datapackage.json`).
