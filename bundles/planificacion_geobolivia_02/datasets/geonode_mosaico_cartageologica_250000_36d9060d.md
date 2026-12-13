---
type: "Dataset"
title: "250000 - SERGEOTECMIN"
description: "Cobertura de cartas geológicas escala 1:100000 del territorio nacional, elaborado por el Servicio Nacional de Geología y Técnico de Minas (SERGEOTECMIN) en base a la distribución de cartas geológicas disponibles en el año 2014 a escala 1:250000."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mosaico_cartageologica_250000_36d9060d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mosaico_cartageologica_250000_36d9060d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mosaico_cartageologica_250000_36d9060d/metadata.json"
    title: "Metadatos de geonode:mosaico_cartageologica_250000_36d9060d en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mosaico_cartageologica_250000_36d9060d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "250000 - SERGEOTECMIN"
    alt_label:
      - "geonode:mosaico_cartageologica_250000_36d9060d"
      - "geodatosbolivia_planificacion_geobolivia_geonode_mosaico_cartageologica_250000_36d9060d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mosaico_cartageologica_250000_36d9060d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1717588
      sha256: "d08f0a6a3c432b2f866225e01808b555af3ce4fcd5d1f6523984ffeef8bbb276"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mosaico_cartageologica_250000_36d9060d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5067136
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_mosaico_cartageologica_250000_36d9060d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 226876
      sha256: "8a3d7636d5c2125d38678a33c182a12e42f55067e791ae4792c9c5152e737653"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mosaico_cartageologica_250000_36d9060d/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mosaico_cartageologica_250000_36d9060d/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mosaico_cartageologica_250000_36d9060d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644827, -22.906568, -57.454433, -9.669633]
---

# 250000 - SERGEOTECMIN

Cobertura de cartas geológicas escala 1:100000 del territorio nacional, elaborado por el Servicio Nacional de Geología y Técnico de Minas (SERGEOTECMIN) en base a la distribución de cartas geológicas disponibles en el año 2014 a escala 1:250000.

## Ficha técnica

- **Capa original:** `geonode:mosaico_cartageologica_250000_36d9060d`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_mosaico_cartageologica_250000_36d9060d`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mosaico_cartageologica_250000_36d9060d)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 132
- **Extensión WGS84:** `[-69.644827, -22.906568, -57.454433, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mosaico_cartageologica_250000_36d9060d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_mosaico_cartageologica_250000_36d9060d) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_mosaico_cartageologica_250000_36d9060d`).
[^metadata]: Metadatos de geonode:mosaico_cartageologica_250000_36d9060d en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mosaico_cartageologica_250000_36d9060d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_mosaico_cartageologica_250000_36d9060d/datapackage.json`).
