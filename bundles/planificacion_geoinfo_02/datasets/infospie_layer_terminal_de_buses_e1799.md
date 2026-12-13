---
type: "Dataset"
title: "layer_terminal_de_buses_e1799"
description: "Capa vectorial infospie:layer_terminal_de_buses_e1799 de Sistema GeoInfo del Ministerio de Planificación archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_terminal_de_buses_e1799"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_terminal_de_buses_e1799)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_terminal_de_buses_e1799/metadata.json"
    title: "Metadatos de infospie:layer_terminal_de_buses_e1799 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_terminal_de_buses_e1799/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_terminal_de_buses_e1799"
    alt_label:
      - "infospie:layer_terminal_de_buses_e1799"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_terminal_de_buses_e1799"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_terminal_de_buses_e1799/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4806
      sha256: "1d9230853ee4b16a912b022a2ed47831d3ee32a60c00b5f06ab73a5f02ebb99b"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_terminal_de_buses_e1799/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9334
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_terminal_de_buses_e1799/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20722
      sha256: "02641e73bc0eefc05586d79018221f4bf0ea9dcac8335c0140e88f3487ad1dca"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_terminal_de_buses_e1799/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_terminal_de_buses_e1799/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_terminal_de_buses_e1799/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.755084, -22.734296, -57.715417, -10.850002]
---

# layer_terminal_de_buses_e1799

Capa vectorial infospie:layer_terminal_de_buses_e1799 de Sistema GeoInfo del Ministerio de Planificación archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infospie:layer_terminal_de_buses_e1799`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_terminal_de_buses_e1799`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_terminal_de_buses_e1799)[^archive]
- **Fecha de archivado:** `2026-05-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 32
- **Extensión WGS84:** `[-68.755084, -22.734296, -57.715417, -10.850002]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_terminal_de_buses_e1799/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_terminal_de_buses_e1799) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_terminal_de_buses_e1799`).
[^metadata]: Metadatos de infospie:layer_terminal_de_buses_e1799 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_terminal_de_buses_e1799/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_terminal_de_buses_e1799/datapackage.json`).
