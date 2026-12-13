---
type: "Dataset"
title: "100000 - SERGEOTECMIN"
description: "Cobertura de cartas geológicas escala 1:100000 del territorio nacional, elaborado por el Servicio Nacional de Geología y Técnico de Minas (SERGEOTECMIN) en base a la distribución de cartas geológicas disponibles en el año 2014 a escala 1:100000."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mosaico_cartageologica_100000_ddbb392b"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mosaico_cartageologica_100000_ddbb392b)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mosaico_cartageologica_100000_ddbb392b/metadata.json"
    title: "Metadatos de geonode:mosaico_cartageologica_100000_ddbb392b en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mosaico_cartageologica_100000_ddbb392b/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "100000 - SERGEOTECMIN"
    alt_label:
      - "geonode:mosaico_cartageologica_100000_ddbb392b"
      - "geodatosbolivia_planificacion_geobolivia_geonode_mosaico_cartageologica_100000_ddbb392b"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mosaico_cartageologica_100000_ddbb392b/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1735414
      sha256: "bc03dbe774b014d23f3348f64a0586e8d33d1077dcc3cff14d6e698bd8d70f62"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mosaico_cartageologica_100000_ddbb392b/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5480171
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mosaico_cartageologica_100000_ddbb392b/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 234630
      sha256: "af4b30fe146301f2dbeb37c119374fe9d2081b83390b7c962dfbf7b95b1eab1d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mosaico_cartageologica_100000_ddbb392b/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mosaico_cartageologica_100000_ddbb392b/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mosaico_cartageologica_100000_ddbb392b/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644827, -22.906568, -57.454433, -9.669633]
---

# 100000 - SERGEOTECMIN

Cobertura de cartas geológicas escala 1:100000 del territorio nacional, elaborado por el Servicio Nacional de Geología y Técnico de Minas (SERGEOTECMIN) en base a la distribución de cartas geológicas disponibles en el año 2014 a escala 1:100000.

## Ficha técnica

- **Capa original:** `geonode:mosaico_cartageologica_100000_ddbb392b`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_mosaico_cartageologica_100000_ddbb392b`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mosaico_cartageologica_100000_ddbb392b)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 766
- **Extensión WGS84:** `[-69.644827, -22.906568, -57.454433, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mosaico_cartageologica_100000_ddbb392b/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mosaico_cartageologica_100000_ddbb392b) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mosaico_cartageologica_100000_ddbb392b`).
[^metadata]: Metadatos de geonode:mosaico_cartageologica_100000_ddbb392b en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mosaico_cartageologica_100000_ddbb392b/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mosaico_cartageologica_100000_ddbb392b/datapackage.json`).
