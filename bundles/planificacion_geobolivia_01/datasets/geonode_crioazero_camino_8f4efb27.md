---
type: "Dataset"
title: "Plan Director Cuenca Río Azero - Caminos, Bolivia"
description: "Información geoespacial de los diferentes tipos de caminos que existe en la cuenca del río Azero estos son: Principal o Carretero, Secundario o Vecinal, Senda, Rodera o Vereda. Información obtenida del Viceministerio de Recursos Hídricos y Riego del Ministerio de Medio Ambiente y Agua, ha noviembre…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_crioazero_camino_8f4efb27"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_crioazero_camino_8f4efb27)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crioazero_camino_8f4efb27/metadata.json"
    title: "Metadatos de geonode:crioazero_camino_8f4efb27 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crioazero_camino_8f4efb27/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Azero - Caminos, Bolivia"
    alt_label:
      - "geonode:crioazero_camino_8f4efb27"
      - "geodatosbolivia_planificacion_geobolivia_geonode_crioazero_camino_8f4efb27"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_crioazero_camino_8f4efb27/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1320975
      sha256: "40a7cd0cb69da2a0b7446602dc3b9e9747eb732e58dcafa8b9cdaf12689b88b7"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_crioazero_camino_8f4efb27/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3769093
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_crioazero_camino_8f4efb27/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 297898
      sha256: "5597d038043712e7a8b04e1fc166f69dfa91b3376e35c3bd259a49e7a1d5545f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crioazero_camino_8f4efb27/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crioazero_camino_8f4efb27/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crioazero_camino_8f4efb27/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.662706, -20.106578, -63.935505, -18.973054]
---

# Plan Director Cuenca Río Azero - Caminos, Bolivia

Información geoespacial de los diferentes tipos de caminos que existe en la cuenca del río Azero estos son: Principal o Carretero, Secundario o Vecinal, Senda, Rodera o Vereda. Información obtenida del Viceministerio de Recursos Hídricos y Riego del Ministerio de Medio Ambiente y Agua, ha noviembre del 2020.

## Ficha técnica

- **Capa original:** `geonode:crioazero_camino_8f4efb27`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_crioazero_camino_8f4efb27`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_crioazero_camino_8f4efb27)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2592
- **Extensión WGS84:** `[-64.662706, -20.106578, -63.935505, -18.973054]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crioazero_camino_8f4efb27/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_crioazero_camino_8f4efb27) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_crioazero_camino_8f4efb27`).
[^metadata]: Metadatos de geonode:crioazero_camino_8f4efb27 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crioazero_camino_8f4efb27/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crioazero_camino_8f4efb27/datapackage.json`).
