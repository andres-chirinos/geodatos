---
type: "Dataset"
title: "Proyectos Exploratorios de Pozos Gasíferos"
description: "El mapa muestra la ubicación geográfica de los proyectos exploratorios de pozos gasíferos a Nivel Nacional."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_proyectos_exploratorios_de_pozos_gasiferos_iq27b"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_proyectos_exploratorios_de_pozos_gasiferos_iq27b)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_proyectos_exploratorios_de_pozos_gasiferos_iq27b/metadata.json"
    title: "Metadatos de infospie:layer_proyectos_exploratorios_de_pozos_gasiferos_iq27b en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_proyectos_exploratorios_de_pozos_gasiferos_iq27b/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Proyectos Exploratorios de Pozos Gasíferos"
    alt_label:
      - "infospie:layer_proyectos_exploratorios_de_pozos_gasiferos_iq27b"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_proyectos_exploratorios_de_pozos_gasiferos_iq27b"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_proyectos_exploratorios_de_pozos_gasiferos_iq27b/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7023
      sha256: "9b3dc49ef7264eb87f01f960ec0e136fdca1a283640551c5b1b1fb169cacfdbf"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_proyectos_exploratorios_de_pozos_gasiferos_iq27b/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 20096
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_proyectos_exploratorios_de_pozos_gasiferos_iq27b/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20522
      sha256: "17b80977e3ecad6c08fb11817e5e54793a02c0b9c3b5810b8a6ad4a155258756"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_proyectos_exploratorios_de_pozos_gasiferos_iq27b/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_proyectos_exploratorios_de_pozos_gasiferos_iq27b/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_proyectos_exploratorios_de_pozos_gasiferos_iq27b/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.578993, -22.684447, -61.07521, -11.506333]
---

# Proyectos Exploratorios de Pozos Gasíferos

El mapa muestra la ubicación geográfica de los proyectos exploratorios de pozos gasíferos a Nivel Nacional.

## Ficha técnica

- **Capa original:** `infospie:layer_proyectos_exploratorios_de_pozos_gasiferos_iq27b`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_proyectos_exploratorios_de_pozos_gasiferos_iq27b`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_proyectos_exploratorios_de_pozos_gasiferos_iq27b)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 47
- **Extensión WGS84:** `[-64.578993, -22.684447, -61.07521, -11.506333]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_proyectos_exploratorios_de_pozos_gasiferos_iq27b/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_proyectos_exploratorios_de_pozos_gasiferos_iq27b) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_proyectos_exploratorios_de_pozos_gasiferos_iq27b`).
[^metadata]: Metadatos de infospie:layer_proyectos_exploratorios_de_pozos_gasiferos_iq27b en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_proyectos_exploratorios_de_pozos_gasiferos_iq27b/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_proyectos_exploratorios_de_pozos_gasiferos_iq27b/datapackage.json`).
