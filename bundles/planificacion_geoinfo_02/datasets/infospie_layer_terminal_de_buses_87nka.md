---
type: "Dataset"
title: "Terminal de buses"
description: "El mapa presenta la localización de terminales de buses departamentales en el Estado Plurinacional de Bolivia hasta el año 2017."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_terminal_de_buses_87nka"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_terminal_de_buses_87nka)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_terminal_de_buses_87nka/metadata.json"
    title: "Metadatos de infospie:layer_terminal_de_buses_87nka en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_terminal_de_buses_87nka/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Terminal de buses"
    alt_label:
      - "infospie:layer_terminal_de_buses_87nka"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_terminal_de_buses_87nka"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_terminal_de_buses_87nka/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4811
      sha256: "9265304149113ea4bb74b4b2eecfb1df4bd85fdfe3d5288ef15e75b24eb23943"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_terminal_de_buses_87nka/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9334
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_terminal_de_buses_87nka/dataset.pmtiles"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_terminal_de_buses_87nka/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_terminal_de_buses_87nka/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_terminal_de_buses_87nka/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.755084, -22.734296, -57.715417, -10.850002]
---

# Terminal de buses

El mapa presenta la localización de terminales de buses departamentales en el Estado Plurinacional de Bolivia hasta el año 2017.

## Ficha técnica

- **Capa original:** `infospie:layer_terminal_de_buses_87nka`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_terminal_de_buses_87nka`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_terminal_de_buses_87nka)[^archive]
- **Fecha de archivado:** `2026-05-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 32
- **Extensión WGS84:** `[-68.755084, -22.734296, -57.715417, -10.850002]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_terminal_de_buses_87nka/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_terminal_de_buses_87nka) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_terminal_de_buses_87nka`).
[^metadata]: Metadatos de infospie:layer_terminal_de_buses_87nka en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_terminal_de_buses_87nka/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_terminal_de_buses_87nka/datapackage.json`).
