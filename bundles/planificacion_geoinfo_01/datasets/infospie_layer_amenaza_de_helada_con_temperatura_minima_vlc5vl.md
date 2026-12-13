---
type: "Dataset"
title: "Amenaza de Helada con Temperatura Mínima"
description: "El mapa presenta el nivel de amenaza de helada con temperaturas mínimas clasificadas por el grado de amenaza en el territorio nacional."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_helada_con_temperatura_minima_vlc5vl"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_helada_con_temperatura_minima_vlc5vl)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_helada_con_temperatura_minima_vlc5vl/metadata.json"
    title: "Metadatos de infospie:layer_amenaza_de_helada_con_temperatura_minima_vlc5vl en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_helada_con_temperatura_minima_vlc5vl/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Amenaza de Helada con Temperatura Mínima"
    alt_label:
      - "infospie:layer_amenaza_de_helada_con_temperatura_minima_vlc5vl"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_helada_con_temperatura_minima_vlc5vl"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_helada_con_temperatura_minima_vlc5vl/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7425182
      sha256: "29898f538eea012f1c3e33a0b6a9f66f7c3977921afc24fcad599d54a5936cfc"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_helada_con_temperatura_minima_vlc5vl/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26132707
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_helada_con_temperatura_minima_vlc5vl/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1931429
      sha256: "29e0fcb7558ef55b7f34977c9cfc69ed56edee60c7fbe7f3ad1408b934a8e2b7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_helada_con_temperatura_minima_vlc5vl/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_helada_con_temperatura_minima_vlc5vl/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_helada_con_temperatura_minima_vlc5vl/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-70.061, -22.913, -57.533, -9.683]
---

# Amenaza de Helada con Temperatura Mínima

El mapa presenta el nivel de amenaza de helada con temperaturas mínimas clasificadas por el grado de amenaza en el territorio nacional.

## Ficha técnica

- **Capa original:** `infospie:layer_amenaza_de_helada_con_temperatura_minima_vlc5vl`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_helada_con_temperatura_minima_vlc5vl`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_helada_con_temperatura_minima_vlc5vl)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1150
- **Extensión WGS84:** `[-70.061, -22.913, -57.533, -9.683]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_helada_con_temperatura_minima_vlc5vl/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_helada_con_temperatura_minima_vlc5vl) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_helada_con_temperatura_minima_vlc5vl`).
[^metadata]: Metadatos de infospie:layer_amenaza_de_helada_con_temperatura_minima_vlc5vl en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_helada_con_temperatura_minima_vlc5vl/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_helada_con_temperatura_minima_vlc5vl/datapackage.json`).
